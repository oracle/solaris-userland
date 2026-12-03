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
BUILD_BITS= 64
include ../../make-rules/shared-macros.mk

COMPONENT_NAME=         nmap
COMPONENT_VERSION=      7.993
COMPONENT_PROJECT_URL=  https://nmap.org/
COMPONENT_ARCHIVE=      $(COMPONENT_SRC).tgz
COMPONENT_ARCHIVE_HASH= \
    sha256:b9477f6208cd67f6de6d0b58cecd61284947f9728b9b3d446bfa6030da088027
COMPONENT_ARCHIVE_URL=  $(COMPONENT_PROJECT_URL)dist/$(COMPONENT_ARCHIVE)
COMPONENT_ANITYA_ID=	2096
COMPONENT_BAID=		470526

include $(WS_MAKE_RULES)/common.mk

# Installation relies on file types in the build directory,
# avoid cloney to properly install nmap.
CLONEY = echo
COMPONENT_PRE_CONFIGURE_ACTION = $(CP) -rp $(SOURCE_DIR)/. $(@D)

CONFIGURE_OPTIONS  +=   LIBS="$(LIBSOCKET) $(LIBNSL)"

# Use Solaris DLPI rather than the mistakenly selected BSD/BPF eth_get().
# This was reported here: https://github.com/ofalk/libdnet/issues/119
CONFIGURE_ENV += ac_cv_dnet_bsd_bpf=no

# Fix 64-bit linking via compiler.
LDFLAGS += $(CC_BITS)

CONFIGURE_OPTIONS  +=   --srcdir=$(BUILD_DIR_64)
CONFIGURE_OPTIONS  +=   --localstatedir=$(VARDIR)
CONFIGURE_OPTIONS  +=   --without-localdirs
CONFIGURE_OPTIONS  +=   --without-zenmap
CONFIGURE_OPTIONS  +=   --with-openssl
CONFIGURE_OPTIONS  +=   --with-libpcap
CONFIGURE_OPTIONS  +=   --with-libpcre
CONFIGURE_OPTIONS  +=   --with-liblua
CONFIGURE_OPTIONS  +=   --with-ncat
CONFIGURE_OPTIONS  +=   --without-ndiff
CONFIGURE_OPTIONS  +=   --with-system-ssl-certs=/etc/certs

# Makefile depends on CC being properly set to determine Nmap version
COMPONENT_BUILD_ENV += CC="$(CC)"
COMPONENT_INSTALL_ENV += CC="$(CC)"
COMPONENT_TEST_ENV += CC="$(CC)"

COMPONENT_BUILD_ENV += PATH="$(GNUBIN):$(PATH)"

# Ensure that the test results are reproducible.
COMPONENT_TEST_TRANSFORMS += -E \
	'-e "s|on port [0-9]+ \\(pid [0-9]+\\)|on port PORT (pid PID)|g" ' \
	'-e "s|^(Ran [0-9]* tests) in .*s|\1|" ' '-e "/Nothing to be done for/d" ' \
	'-e "s|Nmap .* \\( https://nmap.org \\) at .*\\$$|Nmap VERSION ( https://nmap.org ) at DATETIME|g" ' \
	'-e "/Initiating NSE at .*/d" ' '-e "/Completed NSE at .*/d" ' \
	'-e "s|scanned in (.*) seconds|scanned in TIME seconds|g" ' \
	'-e "s|max memory allocated (.*)|max memory allocated MEMORY|g" ' \
	'-e "/ WARNING **/d" ' '-e "/warnings\.warn/d" ' '-e "/cc1plus: note/d" ' \
	'-e "/\/usr\/gcc\/[0-9]+\/bin\/gcc/d" ' '-e "/\/usr\/gcc\/[0-9]+\/bin\/g\+\+/d" '

CBE_PACKAGES += system/network/bpf

REQUIRED_PACKAGES += library/libssh2
REQUIRED_PACKAGES += library/pcre2
REQUIRED_PACKAGES += library/security/openssl-3
REQUIRED_PACKAGES += library/zlib
REQUIRED_PACKAGES += runtime/lua
REQUIRED_PACKAGES += system/library
REQUIRED_PACKAGES += system/library/gcc/gcc-c++-runtime
REQUIRED_PACKAGES += system/library/gcc/gcc-c-runtime
REQUIRED_PACKAGES += system/library/libc
REQUIRED_PACKAGES += system/library/libpcap
REQUIRED_PACKAGES += system/library/math
