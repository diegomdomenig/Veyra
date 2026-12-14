import sys
src = open("C:/Users/diego/AppData/Local/Temp/claude/s/788439766341/scratchpad/r2_flows/m10.py", encoding="utf-8").read()
src = src.replace("res = R.summarise(name, tl, sess, \"M10\", params,", "res = R.summarise(name, tl, sess, \"M10\", params, log=False,")
exec(src)
