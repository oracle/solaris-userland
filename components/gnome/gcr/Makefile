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

BUILD_BITS =            64_and_32
# All components using gobject-introspection must be built with gcc as
# gobject-introspection does not produce correct results when using Studio.
CTF_MODE =		relaxed
include ../../../make-rules/shared-macros.mk

COMPONENT_NAME=		gcr
COMPONENT_VERSION=	3.41.2
COMPONENT_PROJECT_URL=	https://developer.gnome.org/gcr/
COMPONENT_ARCHIVE_HASH= \
	sha256:bad10f3c553a0e1854649ab59c5b2434da22ca1a54ae6138f1f53961567e1ab7
COMPONENT_BUGDB=        gnome/security
COMPONENT_ANITYA_ID=	11801

COMPONENT_BAID=		465775
BUILD_STYLE=            meson

include $(WS_MAKE_RULES)/gnome-component.mk

# For gmtime_r, strptime, timegm.
CFLAGS += -D__EXTENSIONS__=1

# Assumes GNU xgettext in PATH.
CONFIGURE_ENV += PATH=$(GNUBIN):$(PATH)
COMPONENT_BUILD_ENV += PATH=$(GNUBIN):$(PATH)
COMPONENT_INSTALL_ENV += PATH=$(GNUBIN):$(PATH)

# Uses GNU extension for void function returns.
CFLAGS.studio += $(studio_FEATURES_EXTENSIONS)

CONFIGURE_OPTIONS.32 += -Dintrospection=false
# gi-docgen is not packaged for Solaris, so skip generated documentation.
CONFIGURE_OPTIONS += -Dgtk_doc=false
# The GCR 3 SSH agent is a new feature not delivered by this package.
CONFIGURE_OPTIONS += -Dssh_agent=false
# Fix 64-bit builds.
CONFIGURE_OPTIONS += --libexecdir=$(USRLIBDIR)

COMPONENT_TEST_MASTER = $(COMPONENT_TEST_RESULTS_DIR)/results-all.master
# Normalize test names and summaries across Meson output formats.
COMPONENT_TEST_TRANSFORMS += \
	'-e "s/^gcr://; s@ / @ @; s/ - gcr:/ /" ' \
	'-e "s/[[:space:]][[:space:]]*/ /g" ' \
	'-e "/^Expected Fail: 0$$/d; /^Unexpected Pass: 0$$/d" ' \
	'-e "/^Skipped: 0$$/d; /^Timeout: 0$$/d" '

# g-ir-scanner
CC_PIC_MODE = $(CC_PIC_DISABLE)
LD_Z_PIE_MODE = $(LD_Z_PIE_DISABLE)

CBE_PACKAGES += developer/documentation-tool/gtk-doc
CBE_PACKAGES += developer/vala
CBE_PACKAGES += library/desktop/gobject/gobject-introspection
CBE_PACKAGES += library/libxslt

REQUIRED_PACKAGES += library/desktop/cairo
REQUIRED_PACKAGES += library/desktop/gdk-pixbuf
REQUIRED_PACKAGES += library/desktop/gtk3
REQUIRED_PACKAGES += library/desktop/p11-kit
REQUIRED_PACKAGES += library/desktop/pango
REQUIRED_PACKAGES += library/glib2
REQUIRED_PACKAGES += system/library
REQUIRED_PACKAGES += system/library/libc
REQUIRED_PACKAGES += system/library/security/libgcrypt
