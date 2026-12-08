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
# Copyright (c) 2022, 2026, Oracle and/or its affiliates.
#
BUILD_BITS= 64_and_32

include ../../make-rules/shared-macros.mk

COMPONENT_NAME=		zstd
COMPONENT_VERSION=	1.6.0
COMPONENT_BAID=		471613
COMPONENT_ARCHIVE_HASH= sha256:2ba599ae2a257976278e7e71e998433a387bfd18aa7b78678229fd5d84f5e9b8
COMPONENT_LABEL=	v$(COMPONENT_VERSION)
COMPONENT_PROJECT_URL=	https://github.com/meta/zstd
COMPONENT_ARCHIVE_URL=	$(COMPONENT_PROJECT_URL)/releases/download/$(COMPONENT_LABEL)/$(COMPONENT_ARCHIVE)
COMPONENT_SIG_URL=	$(COMPONENT_ARCHIVE_URL).sig
COMPONENT_PUBLIC_KEY_URL= https://raw.githubusercontent.com/meta/zstd/gh-pages/signing-key.asc
COMPONENT_ANITYA_ID=	12083

BUILD_STYLE = justmake

include $(WS_MAKE_RULES)/common.mk

COMPONENT_BUILD_ENV += PATH="$(GNUBIN):$(PATH)"

# Set up arguments for install
COMPONENT_INSTALL_ARGS += PATH="$(GNUBIN):$(PATH)"
COMPONENT_INSTALL_ARGS += CC="$(CC)"
COMPONENT_INSTALL_ARGS += CFLAGS="$(CFLAGS)"
COMPONENT_INSTALL_ARGS += prefix=$(USRDIR)
COMPONENT_INSTALL_ARGS.32 += LIBDIR=$(USRLIBDIR)
COMPONENT_INSTALL_ARGS.64 += LIBDIR=$(USRLIBDIR64)
COMPONENT_INSTALL_ARGS += MANDIR=$(USRSHAREMANDIR)
# 1.6.0 disables legacy formats by default. Retain the shipped v0.5-v0.7
# decoders in both native libraries and the CLI.
COMPONENT_INSTALL_ARGS += ZSTD_LEGACY_SUPPORT=5

COMPONENT_BUILD_ARGS   += $(COMPONENT_INSTALL_ARGS)

# strip -L/usr/lib from 32b. pc-file
COMPONENT_POST_INSTALL_ACTION += $(GSED) -i -e 's|-L\$${libdir}||g' \
  $(PROTO_DIR)/usr/lib/pkgconfig/libzstd.pc ;

# Set up arguments for test
COMPONENT_TEST_MASTER = $(COMPONENT_TEST_RESULTS_DIR)/results-all.master
# Upstream's top-level check runs only basic CLI tests.  Run its native test
# suite so the fuzzer, streaming, thread-pool and dictionary regressions run
# for both library bitnesses as well.
COMPONENT_TEST_DIR = $(@D)/tests
COMPONENT_TEST_TARGETS = test
COMPONENT_TEST_ARGS += CC="$(CC)"
COMPONENT_TEST_ARGS += ZSTD_LEGACY_SUPPORT=5
# The test suite rebuilds the zstd executable.  Use the same compiler, bitness,
# and link-editor hardening environment as the component build.
COMPONENT_TEST_ENV += $(COMPONENT_BUILD_ENV)

# cloney creates symlinks, but zstd tests reject symlink inputs. Replace the
# symlinks under tests and programs with regular files before running tests.
COMPONENT_PRE_TEST_ACTION += \
	$(FIND) $(BUILD_DIR)/$(MACH$(BITS))/tests \
	    $(BUILD_DIR)/$(MACH$(BITS))/programs -type l \
	    -exec $(RM) {} \; ; \
	$(CP) -prL $(SOURCE_DIR)/tests/. \
	    $(BUILD_DIR)/$(MACH$(BITS))/tests/ ; \
	$(CP) -prL $(SOURCE_DIR)/programs/. \
	    $(BUILD_DIR)/$(MACH$(BITS))/programs/ ;

# Keep the existing CLI test list. Native unit tests have numbered, sometimes
# seed-dependent diagnostics. Require the upstream completion marker in the
# master comparison so an incomplete suite cannot pass on CLI labels alone.
COMPONENT_TEST_TRANSFORMS += \
  '-n' \
  '-e "/^test *[0-9]/d"' \
  '-e "/^test/p"' \
  '-e "/^All tests completed successfully$$/p"'

REQUIRED_PACKAGES += compress/lz4
REQUIRED_PACKAGES += compress/xz
REQUIRED_PACKAGES += library/zlib
REQUIRED_PACKAGES += shell/bash
REQUIRED_PACKAGES += shell/ksh93
REQUIRED_PACKAGES += system/library
REQUIRED_PACKAGES += system/library/libc
