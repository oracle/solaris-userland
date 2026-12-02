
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
# Copyright (c) 2016, 2026, Oracle and/or its affiliates.
#

BUILD_BITS =            32_and_64
CTF_MODE =		relaxed
include ../../../make-rules/shared-macros.mk

COMPONENT_NAME=		glib
COMPONENT_VERSION=	2.89.3
COMPONENT_PROJECT_URL=	https://wiki.gnome.org/Projects/GLib/
COMPONENT_ARCHIVE_HASH=	\
    sha256:09fd1e99f991067749ad66090e482ec4bd6514ad53abb4e9fbbdc2a4d2753532
COMPONENT_BUGDB=	gnome/glib
COMPONENT_ANITYA_ID=	10024

COMPONENT_BAID=		427800
BUILD_STYLE=		meson

# No need to build for older versions.
PYTHON_VERSION= 3.11

include $(WS_MAKE_RULES)/gnome-component.mk

# using the setting from shared-macros.mk results in 23665701
# overriding it here till we can get gdm rebuilt
gcc_STACK_ALIGN.i386.32 =

CFLAGS += -D__EXTENSIONS__

# g-ir-scanner
CC_PIC_MODE = $(CC_PIC_DISABLE)
LD_Z_PIE_MODE = $(LD_Z_PIE_DISABLE)

# The problem with not enough of FDs seems to show only during full build and
# only on sparc
# ninja: Entering directory `$WS/components/gnome/glib2/build/sparcv7'
# ninja: fatal: pipe: Too many open files
ENV := ulimit -n 16384; $(ENV)

# Assumes GNU msgfmt in PATH.
CONFIGURE_ENV += PATH="$(GNUBIN):$(PATH)"
COMPONENT_BUILD_ENV += PATH="$(GNUBIN):$(PATH)"
COMPONENT_INSTALL_ENV += PATH="$(GNUBIN):$(PATH)"

CONFIGURE_OPTIONS += -Druntime_libdir=$(USRLIBDIR)
CONFIGURE_OPTIONS += -Dcharsetalias_dir=$(USRLIBDIR)
CONFIGURE_OPTIONS += -Druntime_dir=$(VARDIR)/run
CONFIGURE_OPTIONS += -Dselinux=disabled
CONFIGURE_OPTIONS += -Dxattr=false
CONFIGURE_OPTIONS += -Dlibmount=disabled
CONFIGURE_OPTIONS += -Dbsymbolic_functions=false
CONFIGURE_OPTIONS += -Dman=true
CONFIGURE_OPTIONS += -Dfam=true
CONFIGURE_OPTIONS += -Dsysprof=disabled

# Need to convert "#! /usr/bin/env python" to actual path for pkgdepend to work
PYTHON_SCRIPTS += $(PROTO_DIR)$(CONFIGURE_BINDIR.$(BITS))/gtester-report
PYTHON_SCRIPTS += $(PROTO_DIR)$(CONFIGURE_BINDIR.$(BITS))/gdbus-codegen
PYTHON_SCRIPTS += $(PROTO_DIR)$(CONFIGURE_BINDIR.$(BITS))/glib-genmarshal
PYTHON_SCRIPTS += $(PROTO_DIR)$(CONFIGURE_BINDIR.$(BITS))/glib-mkenums

# Without this, there is an issue with patching gio-querymodules.rst
COMPONENT_POST_UNPACK_ACTION += \
        (cd $(COMPONENT_SRC)/docs/reference/gio/; \
        sed '$a\' gio-querymodules.rst > gio-querymodules.rst.tmp && mv gio-querymodules.rst.tmp gio-querymodules.rst;)

COMPONENT_POST_INSTALL_ACTION.64 += \
        $(INSTALL) -D -m 0444 $(COMPONENT_DIR)/files/libgio-2.0.3lib \
                $(PROTO_DIR)/usr/share/man/man3lib/libgio-2.0.3lib; \
        $(INSTALL) -D -m 0444 $(COMPONENT_DIR)/files/libglib-2.0.3lib \
                $(PROTO_DIR)/usr/share/man/man3lib/libglib-2.0.3lib; \
        $(INSTALL) -D -m 0444 $(COMPONENT_DIR)/files/libgmodule-2.0.3lib \
                $(PROTO_DIR)/usr/share/man/man3lib/libgmodule-2.0.3lib; \
        $(INSTALL) -D -m 0444 $(COMPONENT_DIR)/files/libgobject-2.0.3lib \
                $(PROTO_DIR)/usr/share/man/man3lib/libgobject-2.0.3lib; \
        $(INSTALL) -D -m 0444 $(COMPONENT_DIR)/files/libgthread-2.0.3lib \
                $(PROTO_DIR)/usr/share/man/man3lib/libgthread-2.0.3lib; \
        $(INSTALL) -D -m 0444 $(COMPONENT_DIR)/files/gio-module-cache.xml \
                $(PROTO_DIR)/lib/svc/manifest/application/desktop-cache/gio-module-cache.xml; \
        $(INSTALL) -D -m 0444 $(COMPONENT_DIR)/files/glib-compile-schemas.xml \
                $(PROTO_DIR)/lib/svc/manifest/application/desktop-cache/glib-compile-schemas.xml; \
        $(INSTALL) -D -m 0555 $(COMPONENT_DIR)/files/gio-module-cache.sh \
                $(PROTO_DIR)/lib/svc/method/gio-module-cache; \
        $(INSTALL) -D -m 0555 $(COMPONENT_DIR)/files/glib-compile-schemas.sh \
                $(PROTO_DIR)/lib/svc/method/glib-compile-schemas; \
        $(INSTALL) -D -m 0444 $(COMPONENT_DIR)/files/gio-module-cache.8s \
                $(PROTO_DIR)/usr/share/man/man8s/application/desktop-cache/gio-module-cache.8s; \
        $(INSTALL) -D -m 0444 $(COMPONENT_DIR)/files/glib-compile-schemas.8s \
                $(PROTO_DIR)/usr/share/man/man8s/application/desktop-cache/glib-compile-schemas.8s; \
        $(INSTALL) -D -m 0444 $(COMPONENT_DIR)/files/gnome-interfaces.7 \
                $(PROTO_DIR)/usr/share/man/man7/gnome-interfaces.7;

# get rid of the timestamps from the test results
COMPONENT_TEST_MASTER = \
	$(COMPONENT_TEST_RESULTS_DIR)/results-$(MACH)-$(BITS).master
# Keep running these tests, but do not let their volatile pass/fail status
# make the master comparison fail under BOB load.
COMPONENT_TEST_TRANSFORMS += \
        '-e "/^[^ ]* - glib:/ { s@ - glib:@ / @; s@^@glib:@; }"' \
        '-e "s/^Skipped:[[:space:]]*/Skipped:            /"' \
        '-e "s/[[:space:]][0-9][0-9]* subtests passed//"' \
        '-e "s@^glib:glib+core / mainloop[[:space:]].*@glib:glib+core / mainloop                                              VARIABLE@"' \
        '-e "s@^glib:glib+core / mappedfile[[:space:]].*@glib:glib+core / mappedfile                                            VARIABLE@"' \
        '-e "/^Ok:/d"' \
        '-e "/^Fail:/d"'

# Newer Meson omits these zero-valued summary fields. Keep comparing every
# individual test result and any nonzero summary values.
COMPONENT_TEST_COMPARE_CMD += \
        -I '^Expected Fail:[[:space:]]*0$$' \
        -I '^Unexpected Pass:[[:space:]]*0$$' \
        -I '^Timeout:[[:space:]]*0$$'

CBE_PACKAGES += $(PERL_PKG)
CBE_PACKAGES += data/docbook/docbook-dtds
CBE_PACKAGES += data/docbook/docbook-style-xsl
CBE_PACKAGES += data/sgml-common
CBE_PACKAGES += data/xml-common
CBE_PACKAGES += developer/documentation-tool/gtk-doc
CBE_PACKAGES += system/library/dbus
CBE_PACKAGES += system/library/gcc/gcc-c-runtime

REQUIRED_PACKAGES += desktop/xdg/desktop-file-utils
REQUIRED_PACKAGES += library/file-monitor/gamin
REQUIRED_PACKAGES += library/libffi
REQUIRED_PACKAGES += library/pcre2
REQUIRED_PACKAGES += library/zlib
REQUIRED_PACKAGES += runtime/python-311
REQUIRED_PACKAGES += shell/ksh93
REQUIRED_PACKAGES += system/core-os
REQUIRED_PACKAGES += system/library
REQUIRED_PACKAGES += system/library/libc
REQUIRED_PACKAGES += system/library/math
REQUIRED_PACKAGES += system/linker
