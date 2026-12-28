#!/usr/bin/python
# -*- coding: utf-8 -*-
#
# Licensed under the GNU General Public License, version 3.
# See the file: http://www.gnu.org/licenses/gpl.txt

from pisi.actionsapi import pisitools

def setup():
    pass

def build():
    pass

def install():
    pisitools.doexe("kedi-install", "/usr/bin")
    pisitools.dodoc("LICENSE", "README.md")
