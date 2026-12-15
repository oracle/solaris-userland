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

COMPONENT_NAME=         require-css
COMPONENT_VERSION=      0.1.10
COMPONENT_PROJECT_URL=  https://github.com/guybedford/require-css
COMPONENT_ARCHIVE_HASH= \
    sha256:de79e40ce48b808c8de3583290c6117ca8b3a3b3017130189bdd697fb05d8025
COMPONENT_ARCHIVE_URL=  $(COMPONENT_PROJECT_URL)/archive/refs/tags/$(COMPONENT_VERSION).tar.gz
COMPONENT_BUGDB=        javascript/requirejs
COMPONENT_BAID=         443409

BUILD_STYLE=            pkg

include $(WS_MAKE_RULES)/common.mk

install: prep
