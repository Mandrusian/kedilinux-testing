#!/usr/bin/python
# -*- coding: utf-8 -*-
#
# Licensed under the GNU General Public License, version 3.

from pisi.actionsapi import mesontools
from pisi.actionsapi import pisitools


def setup():
    mesontools.configure("--buildtype=release -Dopengl=true -Ddbus=false -Dwith_docs=false")


def build():
    mesontools.build()


def install():
    mesontools.install()
    pisitools.dodoc("COPYING", "README.md")
