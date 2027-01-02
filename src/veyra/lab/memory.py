"""Memory of the PC and of a process, hard limits on one process or on all workers together, and
the priority of this process (Windows API, no psutil)."""

from __future__ import annotations

import ctypes
import os
import threading
from ctypes import wintypes as w

GB = 1 << 30
BIG = 4.0  # GB: a job whose worker held more when memory ran out may be the cause
SHORT = 75  # exit code of a worker that got no memory (or no database): its job is not to blame
_k32 = ctypes.WinDLL("kernel32", use_last_error=True)
_k32.OpenProcess.restype = _k32.GetCurrentProcess.restype = _k32.CreateJobObjectW.restype = w.HANDLE
_k32.OpenProcess.argtypes = (w.DWORD, w.BOOL, w.DWORD)
_k32.CloseHandle.argtypes = (w.HANDLE,)
_k32.K32GetProcessMemoryInfo.argtypes = (w.HANDLE, ctypes.c_void_p, w.DWORD)
_k32.SetInformationJobObject.argtypes = (w.HANDLE, ctypes.c_int, ctypes.c_void_p, w.DWORD)
_k32.AssignProcessToJobObject.argtypes = (w.HANDLE, w.HANDLE)
_k32.SetPriorityClass.argtypes = (w.HANDLE, w.DWORD)


class _Status(ctypes.Structure):
    _fields_ = [("length", w.DWORD), ("load", w.DWORD)] + [
        (n, ctypes.c_uint64) for n in ("total", "free", "commit", "free_commit", "f3", "f4", "f5")
    ]


class _Counters(ctypes.Structure):
    _fields_ = [("cb", w.DWORD), ("faults", w.DWORD)] + [
        (n, ctypes.c_size_t)
        for n in ("peak_ws", "ws", "q1", "q2", "q3", "q4", "pagefile", "peak_pagefile", "private",
                  "private_ws")
    ] + [("shared", ctypes.c_uint64)]  # fmt: skip


class _Limits(ctypes.Structure):  # JOBOBJECT_EXTENDED_LIMIT_INFORMATION
    _fields_ = [
        ("process_time", ctypes.c_int64), ("job_time", ctypes.c_int64), ("flags", w.DWORD),
        ("min_ws", ctypes.c_size_t), ("max_ws", ctypes.c_size_t), ("processes", w.DWORD),
        ("affinity", ctypes.c_size_t), ("priority", w.DWORD), ("scheduling", w.DWORD),
        ("io", ctypes.c_uint64 * 6), ("process_memory", ctypes.c_size_t),
        ("job_memory", ctypes.c_size_t), ("peak1", ctypes.c_size_t), ("peak2", ctypes.c_size_t),
    ]  # fmt: skip


def free_gb() -> float:
    """Memory available now: physical (the page cache counts as available) or, when that is
    less, what Windows can still promise (RAM and page file)."""
    s = _Status(length=ctypes.sizeof(_Status))
    if not _k32.GlobalMemoryStatusEx(ctypes.byref(s)):
        raise ctypes.WinError(ctypes.get_last_error())
    return min(s.free, s.free_commit) / GB


def private_gb(pid: int) -> float:
    """Private memory of a process: what it alone holds, without shared memory maps (0.0 when
    the process is gone)."""
    return usage_gb(pid)[0]


def usage_gb(pid: int) -> tuple[float, float]:
    """(private memory, the part of it that takes up RAM now) of a process, in GB."""
    h = _k32.OpenProcess(0x1000, False, pid)  # PROCESS_QUERY_LIMITED_INFORMATION
    if not h:
        return 0.0, 0.0
    try:
        c = _Counters(cb=ctypes.sizeof(_Counters))
        ok = _k32.K32GetProcessMemoryInfo(h, ctypes.byref(c), c.cb)
        return (c.private / GB, c.private_ws / GB) if ok else (0.0, 0.0)
    finally:
        _k32.CloseHandle(h)


def peak_gb(pid: int) -> float:
    """The most private memory a running process has held so far, in GB."""
    h = _k32.OpenProcess(0x1000, False, pid)
    if not h:
        return 0.0
    try:
        c = _Counters(cb=ctypes.sizeof(_Counters))
        ok = _k32.K32GetProcessMemoryInfo(h, ctypes.byref(c), c.cb)
        return c.peak_pagefile / GB if ok else 0.0
    finally:
        _k32.CloseHandle(h)


class Peak:
    """``with Peak() as peak``: the most private memory of this process meanwhile, ``peak.gb``."""

    def __enter__(self) -> Peak:
        self.gb, self._over = 0.0, threading.Event()
        self._thread = threading.Thread(target=self._look, daemon=True)
        self._thread.start()
        return self

    def _look(self) -> None:
        while True:
            self.gb = max(self.gb, private_gb(os.getpid()))
            if self._over.wait(0.02):
                return

    def __exit__(self, *_) -> None:
        self._over.set()
        self._thread.join()


def _job() -> int:
    job = _k32.CreateJobObjectW(None, None)
    if not job:
        raise ctypes.WinError(ctypes.get_last_error())
    return job


def _set(job: int, limits: _Limits) -> None:
    if not _k32.SetInformationJobObject(job, 9, ctypes.byref(limits), ctypes.sizeof(limits)):
        raise ctypes.WinError(ctypes.get_last_error())


def _assign(job: int, process: int) -> None:
    if not _k32.AssignProcessToJobObject(job, process):
        raise ctypes.WinError(ctypes.get_last_error())


def give_way() -> None:
    """Run this process below the normal priority: others get the processor first."""
    if not _k32.SetPriorityClass(_k32.GetCurrentProcess(), 0x4000):  # BELOW_NORMAL_PRIORITY_CLASS
        raise ctypes.WinError(ctypes.get_last_error())


def cap(gb: float) -> None:
    """Let this process hold at most ``gb`` of private memory: an allocation beyond it fails
    (``MemoryError``) before it can take the PC's memory. Not undone until the process ends."""
    job = _job()
    _set(job, _Limits(flags=0x100, process_memory=int(gb * GB)))  # JOB_OBJECT_LIMIT_PROCESS_MEMORY
    _assign(job, _k32.GetCurrentProcess())


class Pen:
    """A Windows job object around all workers. Together they get no more memory than ``limit``
    says: Windows refuses the allocation itself, where a look at the free memory every now and
    then comes too late (four threads fill 1 GB in 50 ms). And they end with the process that
    holds the pen, however that ends and whatever they are doing."""

    def __init__(self):
        self._handle = _job()
        self.limit(1024.0)  # none, until somebody has looked

    def add(self, pid: int) -> None:
        h = _k32.OpenProcess(0x0101, False, pid)  # PROCESS_SET_QUOTA | PROCESS_TERMINATE
        if not h:
            raise ctypes.WinError(ctypes.get_last_error())
        try:
            _assign(self._handle, h)
        finally:
            _k32.CloseHandle(h)

    def limit(self, gb: float) -> None:
        # JOB_OBJECT_LIMIT_JOB_MEMORY | JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE; 0 would be refused
        _set(self._handle, _Limits(flags=0x2200, job_memory=max(int(gb * GB), 1 << 20)))

    def close(self) -> None:
        """End every process still inside."""
        _k32.CloseHandle(self._handle)
