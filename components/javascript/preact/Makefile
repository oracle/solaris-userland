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
# Copyright (c) 2026, Oracle and/or its affiliates.
#

BUILD_BITS= NO_ARCH
include ../../../make-rules/shared-macros.mk

COMPONENT_NAME=         preact
COMPONENT_VERSION=      10.26.10
COMPONENT_PROJECT_URL=  https://preactjs.com/
COMPONENT_ARCHIVE=      $(COMPONENT_SRC).tgz
COMPONENT_ARCHIVE_HASH= \
    sha256:c6cef5c4dfefe7f2529aa7281e4636d139f2bd0cfe741d8578fafebcb03fbc70
COMPONENT_ARCHIVE_URL=  https://github.com/preactjs/preact/releases/download/$(COMPONENT_VERSION)/$(COMPONENT_ARCHIVE)
COMPONENT_BUGDB=        javascript/preact
COMPONENT_BAID=         443383

UNPACK_ARGS=            -r $(COMPONENT_SRC)
BUILD_STYLE=            pkg

include $(WS_MAKE_RULES)/common.mk

install: prep
