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

COMPONENT_NAME=         oraclejet-preact
COMPONENT_VERSION=      20.1.5
COMPONENT_PROJECT_URL=  https://www.oracle.com/webfolder/technetwork/jet/
COMPONENT_ARCHIVE=      $(COMPONENT_SRC).tgz
COMPONENT_ARCHIVE_HASH= \
    sha256:0bf986837351baae4bea1dac3beaafd87a21a950b6e9df4ac329605372b5914a
COMPONENT_ARCHIVE_URL=  https://registry.yarnpkg.com/@oracle/oraclejet-preact/-/$(COMPONENT_ARCHIVE)
COMPONENT_BUGDB=        javascript/oraclejet

# Oracle JET Preact is Oracle-owned and does not need its own BAID.  This BAID
# covers the Ramda code incorporated into its selected runtime.
COMPONENT_BAID_RAMDA=     444322

UNPACK_ARGS=            -r $(COMPONENT_SRC)
BUILD_STYLE=            pkg

include $(WS_MAKE_RULES)/common.mk

install: prep
