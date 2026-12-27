#!/usr/bin/python
# -*- coding: utf-8 -*-
#
#
# Licensed under the GNU General Public License, version 3.
# See the file: https://www.gnu.org/licenses/gpl.txt

from pisi.actionsapi import autotools
from pisi.actionsapi import pisitools
from pisi.actionsapi import shelltools
from pisi.actionsapi import get

def setup():
    pass

def build():
    autotools.make("CC=gcc"):

def install():
    shelltools.export("TERMINFO", "%s/usr/share/terminfo" % get.installDIR())
    autotools.rawInstall("PREFIX=/usr DESTDIR=%s" % get.installDIR())
    pisitools.dodoc("LICENSE", "README.md")