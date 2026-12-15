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
# Copyright (c) 2021, 2026, Oracle and/or its affiliates.
#

BUILD_BITS= NO_ARCH
include ../../../make-rules/shared-macros.mk

COMPONENT_NAME=         jquery
COMPONENT_VERSION=      3.7.1
COMPONENT_PROJECT_URL=  https://github.com/jquery/jquery
COMPONENT_ARCHIVE_HASH= \
    sha256:6150ac588f06b2bbcb277bbba6d696c296f1ee88160065a84b56e93c54fd1f64
COMPONENT_ARCHIVE_URL=  $(COMPONENT_PROJECT_URL)/archive/refs/tags/$(COMPONENT_VERSION).tar.gz
COMPONENT_BUGDB=        javascript/jquery
COMPONENT_BAID=         175701

# The selector patches fix dist/jquery.js and keep the module sources in sync.
# Patch the shipped dist/jquery.min.js through exact string replacements to
# avoid carrying its entire minified line in a patch.
# Upstream regenerates jquery.min.js with UglifyJS, which requires Node.js.
# Node.js is not available in the Solaris SPARC build environment.
COMPONENT_POST_UNPACK_ACTION += \
    $(PYTHON) $(COMPONENT_DIR)/patch-minified.py $(SOURCE_DIR)/dist/jquery.min.js

BUILD_STYLE=            pkg

include $(WS_MAKE_RULES)/common.mk

$(UNPACK_STAMP): $(COMPONENT_DIR)/patch-minified.py

install: prep
