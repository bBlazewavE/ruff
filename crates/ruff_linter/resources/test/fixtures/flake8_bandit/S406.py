from xml import sax  # S406
import xml.sax as xmls  # S406
import xml.sax  # S406
from xml.sax import parse  # S406 (dangerous function)
from xml.sax import make_parser  # S406 (dangerous function)
from xml.sax import ContentHandler  # OK (type-only import)
from xml.sax import SAXException  # OK (type-only import)
from xml.sax import parseString, ContentHandler  # S406 (contains dangerous function)
from xml.sax import *  # S406 (wildcard import)
