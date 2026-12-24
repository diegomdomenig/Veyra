"""Memory of the PC and of a process, and a hard cap on a process (Windows API, no psutil)."""

from __future__ import annotations

import ctypes
from ctypes import wintypes as w

GB = 1 << 30
_k32 = ctypes.WinDLL("kernel32", use_last_error=True)
_k32.OpenProcess.restype = _k32.GetCurrentProcess.restype = _k32.CreateJobObjectW.restype = w.HANDLE
_k32.OpenProcess.argtypes = (w.DWORD, w.BOOL, w.DWORD)
_k32.CloseHandle.argtypes = (w.HANDLE,)
_k32.K32GetProcessMemoryInfo.argtypes = (w.HANDLE, ctypes.c_void_p, w.DWORD)
_k32.SetInformationJobObject.argtypes = (w.HANDLE, ctypes.c_int, ctypes.c_void_p, w.DWORD)
_k32.AssignProcessToJobObject.argtypes = (w.HANDLE, w.HANDLE)


class _Status(ctypes.Structure):
    _fields_ = [("length", w.DWORD), ("load", w.DWORD)] + [
        (n, ctypes.c_uint64) for n in ("total", "free", "f1", "f2", "f3", "f4", "f5")
    ]


class _Counters(ctypes.Structure):
    _fields_ = [("cb", w.DWORD), ("faults", w.DWORD)] + [
        (n, ctypes.c_size_t)
        for n in ("peak_ws", "ws", "q1", "q2", "q3", "q4", "pagefile", "peak_pagefile", "private")
    ]


class _Limits(ctypes.Structure):  # JOBOBJECT_EXTENDED_LIMIT_INFORMATION
    _fields_ = [
        ("process_time", ctypes.c_int64), ("job_time", ctypes.c_int64), ("flags", w.DWORD),
        ("min_ws", ctypes.c_size_t), ("max_ws", ctypes.c_size_t), ("processes", w.DWORD),
        ("affinity", ctypes.c_size_t), ("priority", w.DWORD), ("scheduling", w.DWORD),
        ("io", ctypes.c_uint64 * 6), ("process_memory", ctypes.c_size_t),
        ("job_memory", ctypes.c_size_t), ("peak1", ctypes.c_size_t), ("peak2", ctypes.c_size_t),
    ]  # fmt: skip


def free_gb() -> float:
    """Physical memory available now (the page cache counts as available)."""
    s = _Status(length=ctypes.sizeof(_Status))
    if not _k32.GlobalMemoryStatusEx(ctypes.byref(s)):
        raise ctypes.WinError(ctypes.get_last_error())
    return s.free / GB


def private_gb(pid: int) -> float:
    """Private memory of a process: what it alone holds, without shared memory maps (0.0 when
    the process is gone)."""
    h = _k32.OpenProcess(0x1000, False, pid)  # PROCESS_QUERY_LIMITED_INFORMATION
    if not h:
        return 0.0
    try:
        c = _Counters(cb=ctypes.sizeof(_Counters))
        ok = _k32.K32GetProcessMemoryInfo(h, ctypes.byref(c), c.cb)
        return c.private / GB if ok else 0.0
    finally:
        _k32.CloseHandle(h)


def cap(gb: float) -> None:
    """Let this process hold at most ``gb`` of private memory: an allocation beyond it fails
    (``MemoryError``) before it can take the PC's memory. Not undone until the process ends."""
    job = _k32.CreateJobObjectW(None, None)
    lim = _Limits(flags=0x100, process_memory=int(gb * GB))  # JOB_OBJECT_LIMIT_PROCESS_MEMORY
    if not (
        job
        and _k32.SetInformationJobObject(job, 9, ctypes.byref(lim), ctypes.sizeof(lim))
        and _k32.AssignProcessToJobObject(job, _k32.GetCurrentProcess())
    ):
        raise ctypes.WinError(ctypes.get_last_error())
