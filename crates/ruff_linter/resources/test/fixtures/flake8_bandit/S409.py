from xml.dom.pulldom import parseString  # S409 (dangerous function)
import xml.dom.pulldom  # S409
from xml.dom.pulldom import parse  # S409 (dangerous function)
from xml.dom.pulldom import DOMEventStream  # OK (type-only import)
from xml.dom.pulldom import PullDOM  # OK (type-only import)
from xml.dom.pulldom import parse, PullDOM  # S409 (contains dangerous function)
from xml.dom.pulldom import *  # S409 (wildcard import)
