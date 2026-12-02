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
# Copyright (c) 2024, 2026, Oracle and/or its affiliates.
#

BUILD_BITS =            64
# All components using gobject-introspection must be built with gcc as
# gobject-introspection does not produce correct results when using Studio.
CTF_MODE =		relaxed
include ../../../make-rules/shared-macros.mk

COMPONENT_NAME=		gcr
COMPONENT_VERSION=	4.4.1
COMPONENT_PROJECT_URL=	https://developer.gnome.org/gcr/
COMPONENT_ARCHIVE_HASH= \
	sha256:c4442c15d4330f17a1f5194df08c576877af68412ab2521446a93bd5e24c931b
COMPONENT_BUGDB=        gnome/security
COMPONENT_ANITYA_ID=	11801

COMPONENT_BAID=		465773
BUILD_STYLE=            meson

include $(WS_MAKE_RULES)/gnome-component.mk

# Keep askpass socket paths below the AF_UNIX limit.
GCR_TEST_RUNTIME_DIR = $(WS_TOP)/tmp/gcr4-$(MACH64)
COMPONENT_PRE_TEST_ACTION = $(MKDIR) -m 0700 $(GCR_TEST_RUNTIME_DIR);
COMPONENT_POST_TEST_ACTION = $(RM) -r $(GCR_TEST_RUNTIME_DIR);
COMPONENT_TEST_ENV += XDG_RUNTIME_DIR=$(GCR_TEST_RUNTIME_DIR)
include $(WS_MAKE_RULES)/test-x11.mk

# Requires gi-docgen
CONFIGURE_OPTIONS += -Dgtk_doc=false
# The libgcrypt backend aborts secret exchange under Solaris FIPS mode.
CONFIGURE_OPTIONS += -Dcrypto=gnutls
# Disable this for now since its part of gnome-keyring-daemon
CONFIGURE_OPTIONS += -Dssh_agent=false

COMPONENT_TEST_MASTER = $(COMPONENT_TEST_RESULTS_DIR)/results-all.master
COMPONENT_TEST_TRANSFORMS += \
        '-n ' \
	'-e "s/[[:space:]][[:space:]]*/ /g" ' \
	'-e "/^Expected Fail: 0$$/d; /^Unexpected Pass: 0$$/d" ' \
	'-e "/^Skipped: 0$$/d; /^Timeout: 0$$/d" ' \
        '-e "/Ok:/p" ' \
        '-e "/Fail:/p" ' \
        '-e "/Pass:/p" ' \
        '-e "/Skipped:/p" ' \
        '-e "/Timeout:/p" '

# g-ir-scanner
CC_PIC_MODE = $(CC_PIC_DISABLE)
LD_Z_PIE_MODE = $(LD_Z_PIE_DISABLE)

CBE_PACKAGES += library/gnome/libsecret

REQUIRED_PACKAGES += library/desktop/gtk4
REQUIRED_PACKAGES += library/desktop/p11-kit
REQUIRED_PACKAGES += library/desktop/pango
REQUIRED_PACKAGES += library/glib2
REQUIRED_PACKAGES += system/library
REQUIRED_PACKAGES += system/library/libc
REQUIRED_PACKAGES += library/gnutls-3
