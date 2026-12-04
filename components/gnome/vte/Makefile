#
# CDDL HEADER START
#
# The contents of this file are subject to the terms of the
# Common Development and Distribution License (the "License").
# You may not use this file except in compliance with the License.
#
# You can obtain a copy of the license at LICENSE.txt
# or https://oss.oracle.com/licenses/.
# See the License for the specific language governing permissions
# and limitations under the License.
#
# When distributing Covered Code, include this CDDL HEADER in each
# file and include the License file at LICENSE.txt.
# If applicable, add the following below this CDDL HEADER, with the
# fields enclosed by brackets "[]" replaced with your own identifying
# information: Portions Copyright [yyyy] [name of copyright owner]
#
# CDDL HEADER END
#

#
# Copyright (c) 2015, 2026, Oracle and/or its affiliates.
#

BUILD_BITS =            64
# All components using gobject-introspection must be built with gcc as
# gobject-introspection does not produce correct results when using Studio.
CTF_MODE =		relaxed
include ../../../make-rules/shared-macros.mk

COMPONENT_NAME=		vte
COMPONENT_VERSION=	0.84.1
COMPONENT_PROJECT_URL=  https://gitlab.gnome.org/GNOME/vte
COMPONENT_ARCHIVE_HASH= \
	sha256:aca1caa8478aebcdbb1d67897fb3511eb7601debae6810e16a15b6fa25f31ac8
COMPONENT_BUGDB=        gnome/terminal
COMPONENT_ANITYA_ID=	10895

COMPONENT_BAID=		435469
BUILD_STYLE=		meson

TEST_TARGET = $(TEST_64)

include $(WS_MAKE_RULES)/gnome-component.mk

# Required by GCC 14 - needs to be evaluated and properly fixed.
CFLAGS += -Wno-incompatible-pointer-types

# g-ir-scanner
CC_PIC_MODE = $(CC_PIC_DISABLE)
LD_Z_PIE_MODE = $(LD_Z_PIE_DISABLE)

# Assumes GNU xgettext in PATH
CONFIGURE_ENV += PATH=$(GNUBIN):$(PATH)
COMPONENT_BUILD_ENV += PATH=$(GNUBIN):$(PATH)
COMPONENT_INSTALL_ENV += PATH=$(GNUBIN):$(PATH)

PKG_CONFIG_PATHS += $(PKG_CONFIG_PATHS.$(BITS))
LD_OPTIONS += $(LD_OPTIONS.$(BITS))

CONFIGURE_OPTIONS += -D_b_symbolic_functions=false
CONFIGURE_OPTIONS += -Dapp-hidden=true
CONFIGURE_OPTIONS += -Ddocs=false
CONFIGURE_OPTIONS += -Dgtk4=false
CONFIGURE_OPTIONS += -D_systemd=false
CONFIGURE_OPTIONS += -Dterminfo=false

# Do not expose the upstream test application in desktop menus or register it
# as an XDG terminal.
COMPONENT_POST_INSTALL_ACTION += \
	$(RM) $(PROTOUSRSHAREDIR)/applications/org.gnome.Vte.App.Gtk3.desktop \
	    $(PROTOUSRSHAREDIR)/xdg-terminals/org.gnome.Vte.App.Gtk3.desktop ;

CBE_PACKAGES += compress/lz4
CBE_PACKAGES += developer/vala
CBE_PACKAGES += library/desktop/gobject/gobject-introspection
CBE_PACKAGES += library/fmt

REQUIRED_PACKAGES += compress/lz4
REQUIRED_PACKAGES += library/desktop/at-spi2-core
REQUIRED_PACKAGES += library/desktop/cairo
REQUIRED_PACKAGES += library/desktop/fribidi
REQUIRED_PACKAGES += library/desktop/gdk-pixbuf
REQUIRED_PACKAGES += library/desktop/gtk3
REQUIRED_PACKAGES += library/desktop/pango
REQUIRED_PACKAGES += library/glib2
REQUIRED_PACKAGES += library/gnutls-3
REQUIRED_PACKAGES += library/icu
REQUIRED_PACKAGES += library/pcre2
REQUIRED_PACKAGES += system/library
REQUIRED_PACKAGES += system/library/gcc/gcc-c++-runtime
REQUIRED_PACKAGES += system/library/gcc/gcc-c-runtime
REQUIRED_PACKAGES += system/library/libc
REQUIRED_PACKAGES += system/library/math
