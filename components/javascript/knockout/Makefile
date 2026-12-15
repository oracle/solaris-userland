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

COMPONENT_NAME=         knockout
COMPONENT_VERSION=      3.5.1
COMPONENT_PROJECT_URL=  https://github.com/knockout/knockout
# The npm release contains both ready-to-ship browser builds and the license.
COMPONENT_ARCHIVE=      $(COMPONENT_SRC).tgz
COMPONENT_ARCHIVE_HASH= \
    sha256:76434d50e6148777466428a952f668f399fbf05fb85c1c0978ba10d4b4e565fe
COMPONENT_ARCHIVE_URL=  https://registry.yarnpkg.com/knockout/-/$(COMPONENT_ARCHIVE)

COMPONENT_BUGDB=        javascript/knockout
COMPONENT_BAID=         443144

BUILD_STYLE=            pkg
UNPACK_ARGS=            -r $(COMPONENT_SRC)

include $(WS_MAKE_RULES)/common.mk

install: prep
