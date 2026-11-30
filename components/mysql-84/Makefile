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
# Copyright (c) 2016, 2026, Oracle and/or its affiliates.
#

BUILD_BITS =		64
CTF_MODE =		off	# C++
export PARFAIT_BUILD =	no
include ../../make-rules/shared-macros.mk

# This component does not fully specify dependencies of shared objects
LD_SHARED_OPTIONS_Z_DEFS=

MAJOR_VERSION=8.4
MICRO_VERSION=13
UPDATE_VERSION=1

COMPONENT_NAME        = mysql
COMPONENT_VERSION     = $(MAJOR_VERSION).$(MICRO_VERSION).$(UPDATE_VERSION)
COMPONENT_SRC         = $(COMPONENT_NAME)-$(COMPONENT_VERSION)
COMPONENT_ARCHIVE_HASH= \
			sha256:e4b78afe83375e672f674662725049e17db17db2fb18060c64933e54e1ec6502
COMPONENT_ARCHIVE_URL = https://dev.mysql.com/get/Downloads/MySQL-$(MAJOR_VERSION)/$(COMPONENT_ARCHIVE)
COMPONENT_SIG_URL = https://cdn.mysql.com/Downloads/MySQL-$(MAJOR_VERSION)/$(COMPONENT_ARCHIVE).asc
COMPONENT_PUBLIC_KEY_URL = https://repo.mysql.com/RPM-GPG-KEY-mysql-2025
COMPONENT_PROJECT_URL = https://dev.mysql.com/
COMPONENT_BUGDB       = database/mysql
COMPONENT_ANITYA_ID=	334

BUILD_STYLE= cmake
SYSTEM_TEST_TARGET= $(NO_TESTS)

# MySQL being one of Oracle's own product doesn't require to have a BAID
# License number, but it uses Boost and others, which do have such a requirement.
COMPONENT_BAID_BOOST=177142
COMPONENT_BAID_GOOGLE_TEST=353577
COMPONENT_BAID_LIBBACTRACE=353735
COMPONENT_BAID_LIBCNO=177135
COMPONENT_BAID_LZ4=189541 # this covers lz4 xxhash.h usage (elsewhere system lz4 is used)
COMPONENT_BAID_PROTOBUF=177136 # this covers also Abseil
COMPONENT_BAID_RAPID_JSON=177138
COMPONENT_BAID_UNORDERED_DENSE=177139
COMPONENT_BAID_XXHASH=326758

include $(WS_MAKE_RULES)/common.mk

# Not all contents from "extra" directory is really needed for MySQL Server.
NOT_NEEDED_EXTRAS += curl
NOT_NEEDED_EXTRAS += icu
NOT_NEEDED_EXTRAS += libedit
NOT_NEEDED_EXTRAS += libfido2
NOT_NEEDED_EXTRAS += zlib
NOT_NEEDED_EXTRAS += zstd
NOT_NEEDED_EXTRAS += duktape
NOT_NEEDED_EXTRAS += tirpc
NOT_NEEDED_EXTRAS += libcbor
NOT_NEEDED_EXTRAS += gperftools
NOT_NEEDED_EXTRAS += doxygen-awesome

# Make it clear which BAIDs are really needed.
COMPONENT_PREP_ACTION = (cd $(SOURCE_DIR)/extra; $(RM) -r $(NOT_NEEDED_EXTRAS));

PKG_MACROS+= MAJOR_VERSION=$(MAJOR_VERSION)

# This component uses cmake to generate Makefiles and thus does not
# run any configure script
CMAKE               = $(shell which cmake)
CMAKE_PREFIX        = $(USRDIR)/mysql/$(MAJOR_VERSION)
CONFDIR             = $(ETCDIR)/mysql/$(MAJOR_VERSION)
DATA_PREFIX         = $(VARDIR)/mysql/$(MAJOR_VERSION)

# The install layout differs from "INSTALL_LAYOUT=STANDALONE" in that
# we put scripts into the "bin" directory and the "lib" directory has
# an architecture subdirectory. We also use a simplified CFLAGS/CXXFLAGS
# setting and let the MySQL CMake setup add the other flags.
# For "lib", 64-bit uses subdir but 32-bit does not
CMAKE_BINDIR.64     = bin
CMAKE_LIBDIR.64     = lib/$(MACH64)
CMAKE_PLUGINDIR.64  = lib/$(MACH64)/plugin

# Providing component specific build options to cmake
CMAKE_OPTIONS += -DBUILD_CONFIG=mysql_release
CMAKE_OPTIONS += -DINSTALL_LAYOUT=STANDALONE
CMAKE_OPTIONS += -DCMAKE_INSTALL_PREFIX=$(CMAKE_PREFIX)
CMAKE_OPTIONS += -DINSTALL_BINDIR=$(CMAKE_BINDIR.$(BITS))
CMAKE_OPTIONS += -DINSTALL_SBINDIR=$(CMAKE_BINDIR.$(BITS))
CMAKE_OPTIONS += -DINSTALL_SCRIPTDIR=$(CMAKE_BINDIR.$(BITS))
CMAKE_OPTIONS += -DINSTALL_LIBDIR=$(CMAKE_LIBDIR.$(BITS))
CMAKE_OPTIONS += -DINSTALL_PLUGINDIR=$(CMAKE_PLUGINDIR.$(BITS))
CMAKE_OPTIONS += -DSYSCONFDIR=$(CONFDIR)
CMAKE_OPTIONS += -DMYSQL_DATADIR=$(DATA_PREFIX)
CMAKE_OPTIONS += -DENABLED_LOCAL_INFILE=ON
CMAKE_OPTIONS += -DCMAKE_CXX_COMPILER=$(CXX)
CMAKE_OPTIONS += -DCMAKE_C_COMPILER=$(CC)

CMAKE_OPTIONS += '-DCOMPILATION_COMMENT=MySQL Community Server (GPL)'

CMAKE_OPTIONS += -DWITH_CURL=system
CMAKE_OPTIONS += -DWITH_EDITLINE=system
CMAKE_OPTIONS += -DWITH_LZ4=system
CMAKE_OPTIONS += -DWITH_ZLIB=system
CMAKE_OPTIONS += -DWITH_ZSTD=system
CMAKE_OPTIONS += -DWITH_ICU=system
CMAKE_OPTIONS += -DWITH_SSL="system"
CMAKE_OPTIONS += -DWITH_ROUTER=OFF
CMAKE_OPTIONS += -DCMAKE_VERBOSE_MAKEFILE:BOOL=TRUE

COMPONENT_TEST_MASTER = $(COMPONENT_TEST_RESULTS_DIR)/results-all.master

COMPONENT_TEST_TRANSFORMS +=  \
	'-e "s/   [0-9]\.[0-9][0-9] sec//" '  \
	'-e "s/  [0-9][0-9]\.[0-9][0-9] sec//" '  \
	'-e "s/ [0-9][0-9][0-9]\.[0-9][0-9] sec//" ' \
	'-e "s/[0-9][0-9][0-9][0-9]\.[0-9][0-9] sec//" ' \
	'-e "/Running tests.../d" ' \
	'-e "/^Total Test time/d" '

CBE_PACKAGES += library/libevent

REQUIRED_PACKAGES += $(PERL_PKG)
REQUIRED_PACKAGES += compress/lz4
REQUIRED_PACKAGES += compress/zstd
REQUIRED_PACKAGES += library/icu
REQUIRED_PACKAGES += library/libedit
REQUIRED_PACKAGES += library/security/openssl-3
REQUIRED_PACKAGES += library/zlib
REQUIRED_PACKAGES += shell/bash
REQUIRED_PACKAGES += shell/ksh93
REQUIRED_PACKAGES += system/core-os
REQUIRED_PACKAGES += system/library
REQUIRED_PACKAGES += system/library/gcc/gcc-c++-runtime
REQUIRED_PACKAGES += system/library/gcc/gcc-c-runtime
REQUIRED_PACKAGES += system/library/libc
REQUIRED_PACKAGES += system/library/math
REQUIRED_PACKAGES += system/network
