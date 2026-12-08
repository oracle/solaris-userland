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

BUILD_BITS=		64_and_32
include ../../../make-rules/shared-macros.mk

COMPONENT_NAME=		speex
COMPONENT_VERSION=	1.2.1
COMPONENT_PROJECT_URL=	https://www.speex.org/
COMPONENT_ARCHIVE_HASH= \
	sha256:4b44d4f2b38a370a2d98a78329fefc56a0cf93d1c1be70029217baae6628feea
COMPONENT_ARCHIVE_URL=	https://downloads.xiph.org/releases/speex/$(COMPONENT_ARCHIVE)
COMPONENT_SIG_URL=	$(COMPONENT_ARCHIVE_URL).asc
COMPONENT_PUBLIC_KEY_URL= https://github.com/tmatth.gpg
COMPONENT_BUGDB=	gnome/multimedia
COMPONENT_ANITYA_ID=	8419
COMPONENT_BAID=		473984

COMPONENT_NAME_dsp=	speexdsp
COMPONENT_VERSION_dsp=	1.2.1
COMPONENT_SRC_dsp=	$(COMPONENT_NAME_dsp)-$(COMPONENT_VERSION_dsp)
COMPONENT_ARCHIVE_dsp=	$(COMPONENT_SRC_dsp).tar.gz
COMPONENT_ARCHIVE_HASH_dsp= \
	sha256:8c777343e4a6399569c72abc38a95b24db56882c83dbdb6c6424a5f4aeb54d3d
COMPONENT_ARCHIVE_URL_dsp= $(dir $(COMPONENT_ARCHIVE_URL))$(COMPONENT_ARCHIVE_dsp)
COMPONENT_SIG_URL_dsp=	$(COMPONENT_ARCHIVE_URL_dsp).asc
COMPONENT_PUBLIC_KEY_URL_dsp= $(COMPONENT_PUBLIC_KEY_URL)

TEST_TARGET = $(NO_TESTS)

include $(WS_MAKE_RULES)/common.mk

CONFIGURE_OPTIONS += --disable-static
# Both projects install the same manual.
CONFIGURE_OPTIONS += --docdir=$(USRSHAREDOCDIR)/speex

$(BUILD_DIR_32)-dsp/%: BITS = 32
$(BUILD_DIR_64)-dsp/%: BITS = 64
$(BUILD_DIR_32)-dsp/.configured $(BUILD_DIR_64)-dsp/.configured: \
    CONFIGURE_SCRIPT = $(SOURCE_DIR_dsp)/configure

# Build the codec tools against the new DSP library for the matching ABI.
$(BUILD_DIR_32)/.configured: $(BUILD_DIR_32)-dsp/.installed
$(BUILD_DIR_64)/.configured: $(BUILD_DIR_64)-dsp/.installed
$(BUILD_DIR_32)/.configured $(BUILD_DIR_64)/.configured: private CONFIGURE_ENV += \
    SPEEXDSP_CFLAGS="-I$(PROTOUSRINCDIR)" \
    SPEEXDSP_LIBS="-L$(PROTO_DIR)$(CONFIGURE_LIBDIR.$(BITS)) -lspeexdsp"

CBE_PACKAGES += codec/libvorbis

REQUIRED_PACKAGES += codec/libogg
REQUIRED_PACKAGES += system/library
REQUIRED_PACKAGES += system/library/libc
REQUIRED_PACKAGES += system/library/math
