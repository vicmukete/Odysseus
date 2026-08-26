import requests
import os
from datetime import timedelta
import traceback
import leafmap

from dotenv import load_dotenv
load_dotenv()

'''
GUI - refer to openfreemap
'''

map = leafmap.Map(style="https://tiles.openfreemap.org/styles/fiord",
                   center=[0, 0], 
                   zoom=5)

map.to_html("openfreemap.html")