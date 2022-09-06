import pyperclip
text = pyperclip.paste()
text = text.replace("/en-US/docs", "https://developer.mozilla.org/en-US/docs").replace("</p>\r\n<p>", "<br><br>")
text = text[32:-10]
pyperclip.copy(text)
