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
# Copyright (c) 2012, 2026, Oracle and/or its affiliates.
#
BUILD_BITS= 64
include ../../make-rules/shared-macros.mk

# This component does not fully specify dependencies of shared objects
LD_SHARED_OPTIONS_Z_DEFS=

COMPONENT_NAME=		rsyslog
COMPONENT_VERSION=	8.2610.0
COMPONENT_PROJECT_URL=	https://www.rsyslog.com/
COMPONENT_ARCHIVE_HASH=	sha256:7bdf95e81ea6c0ee5d586342d57d2a6e395b089fb3c67318a0dc555816de404b
COMPONENT_ARCHIVE_URL=	$(COMPONENT_PROJECT_URL)files/download/$(COMPONENT_NAME)/$(COMPONENT_ARCHIVE)
COMPONENT_BUGDB=	service/rsyslog
COMPONENT_ANITYA_ID=	4218
COMPONENT_BAID=		472805

# Libfastjson library statically linked to rsyslog
COMPONENT_NAME_LIB        = libfastjson
COMPONENT_VERSION_LIB     = 1.2609.0
COMPONENT_PROJECT_URL_LIB = https://github.com/rsyslog/libfastjson
COMPONENT_SRC_LIB         = $(COMPONENT_NAME_LIB)-$(COMPONENT_VERSION_LIB)
COMPONENT_ARCHIVE_LIB     = $(COMPONENT_SRC_LIB).tar.gz
COMPONENT_ARCHIVE_HASH_LIB = sha256:7cd6f78c1c07f4140f6976a9a0e0048bcaa7292329c6ac2c0e070383d83d8edd
COMPONENT_ARCHIVE_URL_LIB = https://download.rsyslog.com/libfastjson/$(COMPONENT_ARCHIVE_LIB)
COMPONENT_ANITYA_ID_LIB   = 12043
COMPONENT_BAID_LIB        = 452001

LIB_CONFIGURE := $(BUILD_DIR)/$(COMPONENT_SRC_LIB)/.configured
LIB_BUILD := $(BUILD_DIR)/$(COMPONENT_SRC_LIB)/.built
LIB_TEST_AND_COMPARE := $(BUILD_DIR)/$(COMPONENT_SRC_LIB)/.tested-and-compared

# Only libfastjson has component tests. See TESTING for the installed rsyslog.
TEST_TARGET = $(LIB_TEST_AND_COMPARE)

include $(WS_MAKE_RULES)/common.mk

# Prepare target specific CONFIGURE_OPTIONS
CONFIGURE_OPTIONS += $(TS_CONFIGURE_OPTIONS)

# Makefile.am files of this component are not compatible with Solaris make.
# Use GNU make to avoid the configuration error when makefile fragments are processed.
CONFIGURE_OPTIONS += MAKE=$(GMAKE)

### Libfastjson configuration ###

# Regenerate build files after patching configure.ac and tests/Makefile.am.
COMPONENT_PREP_ACTION += (cd $(SOURCE_DIR) ; autoreconf -fiv )

# Set correct configure source dir
$(LIB_CONFIGURE): SOURCE_DIR = $(SOURCE_DIR_LIB)
# Libfastjson tests can't find their headers or data files unless we clone the source tree
$(LIB_CONFIGURE): COMPONENT_PRE_CONFIGURE_ACTION += ($(CLONEY) $(SOURCE_DIR_LIB) $(BUILD_DIR)/$(COMPONENT_SRC_LIB));
# Build only static library to prevent accidental dynamic linking
$(LIB_CONFIGURE): TS_CONFIGURE_OPTIONS = --disable-shared
# Libfastjson should be built with these flags to prevent link time errors
$(LIB_CONFIGURE): CFLAGS += -fPIC -DPIC

# Reconfigure rsyslog when this recipe or its static libfastjson build changes.
$(CONFIGURE_64): $(MAKEFILE_PREREQ) $(LIB_BUILD)


### Rsyslog ###

# Set libfastjson link variables
TS_CONFIGURE_OPTIONS = LIBFASTJSON_CFLAGS=-I$(BUILD_DIR)/$(COMPONENT_SRC_LIB)
TS_CONFIGURE_OPTIONS += LIBFASTJSON_LIBS="-L$(BUILD_DIR)/$(COMPONENT_SRC_LIB)/.libs -lfastjson"

# This is needed for things to be built correctly.
CFLAGS += -std=c99

# A normal 64-bit build would result in /usr/lib/$(MACH64)/rsyslog but since we
# have a self-contained eco-system, simplify things for customers and just use
# /usr/lib/rsyslog .
CONFIGURE_LIBDIR.64 =	$(CONFIGURE_LIBDIR.32)

# The configure script runs the pkg-config command. This allows it to
# find the non-default GnuTLS v3 library.

# Rsyslog sources contain __FILE__ macros which contain full path to the workspace
# This may appear in debug output which is not nice. By specifying the source
# path relative we force the macro to be relative path too.
TS_CONFIGURE_OPTIONS += --srcdir=../../$(COMPONENT_NAME)-$(COMPONENT_VERSION)
TS_CONFIGURE_OPTIONS += --enable-imsolaris
TS_CONFIGURE_OPTIONS += --enable-mail
TS_CONFIGURE_OPTIONS += --enable-gssapi_krb5
TS_CONFIGURE_OPTIONS += --enable-gnutls
TS_CONFIGURE_OPTIONS += --enable-openssl
TS_CONFIGURE_OPTIONS += --disable-klog
TS_CONFIGURE_OPTIONS += --sbindir=$(USRLIBDIR)/rsyslog

TS_CONFIGURE_OPTIONS += --enable-imfile
TS_CONFIGURE_OPTIONS += --enable-impstats
# We are missing dependencies for pushing statistics
TS_CONFIGURE_OPTIONS += --disable-impstats-push
TS_CONFIGURE_OPTIONS += --enable-mysql
TS_CONFIGURE_OPTIONS += --enable-omstdout
TS_CONFIGURE_OPTIONS += --enable-omuxsock

# Disable AWS Kinesis, it would need testing
TS_CONFIGURE_OPTIONS += --disable-omkinesis
TS_CONFIGURE_OPTIONS += --disable-testbench
TS_CONFIGURE_OPTIONS += --enable-imdiag

# libgcrypt is not approved.
TS_CONFIGURE_OPTIONS += --disable-libgcrypt

# There are man pages in the tarball, which will require modification for
# content. Also, building them from here requires python-docutils.
TS_CONFIGURE_OPTIONS += --disable-generate-man-pages

CONFIGURE_ENV += "MYSQL_CONFIG=/usr/mysql/8.4/bin/mysql_config"

# Make the build verbose, show executed commands
COMPONENT_BUILD_ARGS += AM_DEFAULT_VERBOSITY=1

libtest: $(LIB_TEST_AND_COMPARE)

$(LIB_TEST_AND_COMPARE): COMPONENT_TEST_MASTER = $(COMPONENT_TEST_RESULTS_DIR)/results-libfastjson.master
$(LIB_TEST_AND_COMPARE): COMPONENT_TEST_BUILD_DIR = $(BUILD_DIR)/test/$(COMPONENT_SRC_LIB)

COMPONENT_TEST_TRANSFORMS += '-n -e "/=====/p"'
COMPONENT_TEST_TRANSFORMS += '-e "/PASS/p"'
COMPONENT_TEST_TRANSFORMS += '-e "/SKIP/p"'
COMPONENT_TEST_TRANSFORMS += '-e "/FAIL/p"'
COMPONENT_TEST_TRANSFORMS += '-e "/ERROR/p"'
COMPONENT_TEST_TRANSFORMS += '-e "/TOTAL/p"'
COMPONENT_TEST_TRANSFORMS += '-e "/Testsuite summary/p"'

CBE_PACKAGES += database/mysql-84
CBE_PACKAGES += library/json-c
CBE_PACKAGES += library/liblogging

REQUIRED_PACKAGES += database/mysql-84/library
REQUIRED_PACKAGES += library/gnutls-3
REQUIRED_PACKAGES += library/libestr
REQUIRED_PACKAGES += library/libyaml
REQUIRED_PACKAGES += library/security/openssl-3
REQUIRED_PACKAGES += library/zlib
REQUIRED_PACKAGES += security/kerberos-5
REQUIRED_PACKAGES += shell/ksh93
REQUIRED_PACKAGES += system/core-os
REQUIRED_PACKAGES += system/library
REQUIRED_PACKAGES += system/library/libc
REQUIRED_PACKAGES += system/library/math
REQUIRED_PACKAGES += web/curl
