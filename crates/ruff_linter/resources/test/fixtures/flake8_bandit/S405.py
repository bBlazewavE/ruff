import xml.etree.cElementTree  # S405
from xml.etree import cElementTree  # S405
import xml.etree.ElementTree  # S405
from xml.etree import ElementTree  # S405
from xml.etree.ElementTree import parse  # S405 (dangerous function)
from xml.etree.ElementTree import fromstring  # S405 (dangerous function)
from xml.etree.ElementTree import Element  # OK (type-only import)
from xml.etree.ElementTree import ParseError  # OK (type-only import)
from xml.etree.ElementTree import iterparse, Element  # S405 (contains dangerous function)
from xml.etree.ElementTree import *  # S405 (wildcard import)
