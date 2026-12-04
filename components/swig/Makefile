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
# Copyright (c) 2011, 2026, Oracle and/or its affiliates.
#

# parfait is suddenly unhappy with us (21638460)
export PARFAIT_BUILD=no
BUILD_BITS= 64

include ../../make-rules/shared-macros.mk

COMPONENT_NAME=		swig
COMPONENT_VERSION=	4.5.1
COMPONENT_PROJECT_URL=	https://www.swig.org/
COMPONENT_ARCHIVE_HASH=	\
    sha256:7fec50b27deddab5455a9633780b6341eddfb96215a7619e93a76eb27178f653
COMPONENT_ARCHIVE_URL=	https://prdownloads.sourceforge.net/swig/$(COMPONENT_ARCHIVE)
COMPONENT_ANITYA_ID=	4919

COMPONENT_BAID=		471657

# The upstream shared-pointer tests compile against header-only Boost APIs.
# These headers are used only by the test wrappers and are not installed.
COMPONENT_SRC_1 =	boost_1_89_0
COMPONENT_ARCHIVE_1 =	$(COMPONENT_SRC_1).tar.bz2
COMPONENT_ARCHIVE_HASH_1 = \
    sha256:85a33fa22621b4f314f8e85e1a5e2a9363d22e4f4992925d4bb3bc631b5a0c7a
COMPONENT_ARCHIVE_URL_1 = https://archives.boost.io/release/1.89.0/source/$(COMPONENT_ARCHIVE_1)

include $(WS_MAKE_RULES)/common.mk

PATH=$(SPRO_VROOT)/bin:$(JAVA_HOME)/bin:$(USRBINDIR)

# This is needed because the community provided 'check' target is not viewpath aware
COMPONENT_PRE_CONFIGURE_ACTION =      ($(CLONEY) $(SOURCE_DIR) $(@D))

CONFIGURE_ENV += JAVA_HOME="$(JAVA_HOME)"
CONFIGURE_ENV += MAKE="$(GMAKE)"
# Upstream's program search does not find an absolute python-config path.
CONFIGURE_ENV += PY3CONFIG="$(PYTHON)-config"
# Use the compiler drivers when linking the generated test wrappers.
CONFIGURE_ENV += LDSHARED="$(CC) -shared"
# The Solaris TRYLINKINGWITHCXX default would override CXXSHARED with -Wl,-G.
CONFIGURE_ENV += TRYLINKINGWITHCXX="CXXSHARED=$(CXX) -shared"
CONFIGURE_OPTIONS +=	--with-javaincl="$(JAVA_HOME)/include"
CONFIGURE_OPTIONS +=	--with-python3=$(PYTHON)
CONFIGURE_OPTIONS +=	--with-boost=$(SOURCE_DIR_1)

PROTO_DOC_DIR = $(PROTO_DIR)/$(USRSHAREDIR)/$(COMPONENT_NAME)/$(COMPONENT_VERSION)/doc
BUILD_DOC_DIR = $(BUILD_DIR)/$(MACH64)/Doc

# Copy documentation files into the proto area
COMPONENT_POST_INSTALL_ACTION += ( \
	$(MKDIR) -p $(PROTO_DOC_DIR)/devel; \
	$(CP) $(BUILD_DOC_DIR)/Devel/* $(PROTO_DOC_DIR)/devel/; \
	$(MKDIR) -p $(PROTO_DOC_DIR)/manual; \
	$(CP) $(BUILD_DOC_DIR)/Manual/* $(PROTO_DOC_DIR)/manual/; \
)

# The additional swig specific set of transforms to be applied to the
# test results to try to normalize them.
COMPONENT_TEST_TRANSFORMS += \
	'-e "/Entering directory/d" ' \
	'-e "/Leaving directory/d" ' \
	'-e "s@/lib/$(MACH64)/libc.so@/lib/64/libc.so@g" '

# Keep generation-only coverage for the other languages.  Run the full
# upstream Python suite, including compilation and runtime checks, to exercise
# the generated cdata and director wrappers.
COMPONENT_TEST_TARGETS = \
	partialcheck-guile-test-suite \
	partialcheck-lua-test-suite \
	partialcheck-perl5-test-suite \
	partialcheck-php-test-suite \
	check-python-test-suite \
	partialcheck-ruby-test-suite

# Upstream's example makefile uses separate flags from the generator build.
COMPONENT_TEST_ARGS += EXTRA_CFLAGS="$(CFLAGS)"
# GCC cannot emit CTF for the C++20 dialect selected by the upstream suite.
COMPONENT_TEST_ARGS += EXTRA_CXXFLAGS="$(filter-out -gctf,$(CXXFLAGS))"
COMPONENT_TEST_ARGS += NOSKIP=1

CBE_PACKAGES += runtime/python-313

REQUIRED_PACKAGES += library/pcre2
REQUIRED_PACKAGES += library/zlib
REQUIRED_PACKAGES += system/library
REQUIRED_PACKAGES += system/library/gcc/gcc-c++-runtime
REQUIRED_PACKAGES += system/library/gcc/gcc-c-runtime
REQUIRED_PACKAGES += system/library/libc
