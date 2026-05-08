pkgname = "idesk"
pkgver = "0.7.9"
pkgrel = 0
build_style = "gnu_configure"
configure_args = [
    "--enable-shape",
    "--enable-svg",
    "--enable-libsn",
]
hostmakedepends = [
    "automake",
    "pkgconf",
    "slibtool",
]
makedepends = [
    "gdk-pixbuf-devel",
    "imlib2-devel",
    "libice-devel",
    "librsvg-devel",
    "libsm-devel",
    "libx11-devel",
    "libxext-devel",
    "libxft-devel",
    "startup-notification-devel",
]
pkgdesc = "Program for drawing desktop icons on the X root window"
license = "BSD-3-Clause"
url = "https://github.com/neagix/idesk"
_commit = "15f0b51dc7c7adbdf191481423793d7726fa8fab"
source = f"https://codeload.github.com/neagix/idesk/tar.gz/{_commit}>idesk-{pkgver}.tar.gz"
sha256 = "a3e41968c358e115fece2a1df8e5efb4bf86e4e49b1dce3bd9a99f8920974d5e"
tool_flags = {"CXXFLAGS": ["-std=c++11"]}
# no upstream test suite; cross build is not verified for this old autotools tree
options = ["!check", "!cross"]


def install(self):
    # Upstream's install-data-local refers to README while the repository ships
    # README.md; install only the known-good artifacts explicitly.
    self.install_bin("build/src/idesk")
    self.install_file("README.md", "usr/share/doc/idesk", name="README.md")
    self.install_license("COPYING")