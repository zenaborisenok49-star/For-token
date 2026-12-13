import os
import sys
import webview

def get_html_path():
  if hasattr(sys, '_MEIPASS'):
    return os.path.join(sys._MEIPASS, 'index.html')
  return os.path.abspath('index.html')

if __name__ == '__main__':
  webview.create_window(
      'F-Token Clicker 4:3',
      url=f'file://{get_html_path()}',
      width=740,
      height=860,
      resizable=True,
  )
  webview.start()
