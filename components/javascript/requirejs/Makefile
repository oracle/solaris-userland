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

COMPONENT_NAME=         requirejs
COMPONENT_VERSION=      2.3.8
COMPONENT_PROJECT_URL=  https://github.com/requirejs/requirejs
COMPONENT_ARCHIVE_HASH= \
    sha256:31ce2e19c8d358601e7e3b245753084f3bbc4969e3c7967df1d4f264ffce25a8
COMPONENT_ARCHIVE_URL=  $(COMPONENT_PROJECT_URL)/archive/refs/tags/$(COMPONENT_VERSION).tar.gz
COMPONENT_BUGDB=        javascript/requirejs
COMPONENT_BAID=         443482

BUILD_STYLE=            pkg

include $(WS_MAKE_RULES)/common.mk

install: prep
