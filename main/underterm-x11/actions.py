from pisi.actionsapi import autotools
from pisi.actionsapi import pisitools

def setup():
    pass

def build():
    autotools.make("x11")

def install():
    autotools.rawInstall("DESTDIR=%s PREFIX=/usr TERMINFO=%s/usr/share/terminfo" % (get.installDIR(), get.installDIR()))