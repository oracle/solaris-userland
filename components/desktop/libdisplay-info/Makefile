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
# Copyright (c) 2026, Oracle and/or its affiliates.
#

BUILD_BITS = 64
BUILD_STYLE = meson
include ../../../make-rules/shared-macros.mk

COMPONENT_NAME = libdisplay-info
COMPONENT_VERSION = 0.3.0
COMPONENT_PROJECT_URL = https://gitlab.freedesktop.org/emersion/libdisplay-info
COMPONENT_ARCHIVE = $(COMPONENT_SRC).tar.xz
COMPONENT_ARCHIVE_HASH = sha256:6ae77cd937f9cf7d1321d35c116062c4911e8447010a6a713ac4286f7a9d5987
COMPONENT_ARCHIVE_URL = $(COMPONENT_PROJECT_URL)/-/releases/$(COMPONENT_VERSION)/downloads/$(COMPONENT_ARCHIVE)
COMPONENT_BUGDB = gnome/libraries
COMPONENT_BAID = 475664

# pnp.ids is compiled into the library; use a reproducible source archive.
HWDATA_VERSION = 0.398
COMPONENT_SRC_hwdata = hwdata-$(HWDATA_VERSION)
COMPONENT_ARCHIVE_hwdata = $(COMPONENT_SRC_hwdata).tar.gz
COMPONENT_ARCHIVE_HASH_hwdata = sha256:cd52f7eb5c0f438a3605d1799d9f345a2894ad0f269ab6e8441f55e27e80dd78
COMPONENT_ARCHIVE_URL_hwdata = https://github.com/vcrhonek/hwdata/archive/refs/tags/v$(HWDATA_VERSION).tar.gz

include $(WS_MAKE_RULES)/common.mk

LDFLAGS += -Wl,-z,gnu-version-script-compat

# Native pkg-config data points upstream at the pinned build-only database.
COMPONENT_PRE_CONFIGURE_ACTION += \
    $(MKDIR) $(BUILD_DIR)/hwdata; \
    $(GSED) -e 's|@prefix@|/usr|g' \
        -e 's|@datadir@|/usr/share|g' \
        -e 's|@pkgdatadir@|$(COMPONENT_DIR)/$(COMPONENT_SRC_hwdata)|g' \
        -e 's|@NAME@|hwdata|g' -e 's|@VERSION@|$(HWDATA_VERSION)|g' \
        $(COMPONENT_DIR)/$(COMPONENT_SRC_hwdata)/hwdata.pc.in > $(BUILD_DIR)/hwdata/hwdata.pc

PKG_CONFIG_PATHS += $(BUILD_DIR)/hwdata
COMPONENT_TEST_ENV += PATH="$(GNUBIN):$(PATH)"

REQUIRED_PACKAGES += system/library
REQUIRED_PACKAGES += system/library/libc
REQUIRED_PACKAGES += system/library/math
