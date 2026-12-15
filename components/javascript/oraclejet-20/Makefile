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

COMPONENT_NAME=         oraclejet
COMPONENT_VERSION=      20.1.5
COMPONENT_PROJECT_URL=  https://www.oracle.com/webfolder/technetwork/jet/
COMPONENT_ARCHIVE=      $(COMPONENT_SRC).tgz
COMPONENT_ARCHIVE_HASH= \
    sha256:8e52f547043def84470804788178091af2fcb2ac4b8670dde7b651b3f0563046
COMPONENT_ARCHIVE_URL=  https://registry.yarnpkg.com/@oracle/oraclejet/-/$(COMPONENT_ARCHIVE)
COMPONENT_BUGDB=        javascript/oraclejet

# Minimum versions for the separately packaged runtime dependencies.
HAMMERJS_VERSION=          2.0.8
JQUERY_VERSION=            3.7.1
KNOCKOUT_VERSION=          3.5.1
ORACLEJET_PREACT_VERSION=  20.1.5
PREACT_VERSION=            10.26.10
REQUIRE_CSS_VERSION=       0.1.10
REQUIREJS_VERSION=         2.3.8
REQUIREJS_TEXT_VERSION=    2.0.16
SIGNALS_VERSION=           1.0.0

# Oracle JET is Oracle-owned and does not need its own BAID.  These BAIDs cover
# the fourth-party components incorporated into the shipped JET runtime.
COMPONENT_BAID_EXPRESSION_EVAL=          443722
COMPONENT_BAID_FOUNDATION_RESPONSIVE=    445641
COMPONENT_BAID_JQUERY_COLOR=             443738
COMPONENT_BAID_JQUERY_UI=                443777
COMPONENT_BAID_JSEP=                     443793
COMPONENT_BAID_KNOCKOUT_FAST_FOREACH=    443828
COMPONENT_BAID_NORMALIZE_CSS=            444280
COMPONENT_BAID_RAMDA=                    444322
COMPONENT_BAID_REQUIREJS_I18N=           444402
COMPONENT_BAID_SELECT2=                  444984
COMPONENT_BAID_TOUCHR=                   444997

UNPACK_ARGS=            -r $(COMPONENT_SRC)
BUILD_STYLE=            pkg

PKG_VARS+= HAMMERJS_VERSION JQUERY_VERSION KNOCKOUT_VERSION
PKG_VARS+= ORACLEJET_PREACT_VERSION PREACT_VERSION
PKG_VARS+= REQUIRE_CSS_VERSION REQUIREJS_VERSION REQUIREJS_TEXT_VERSION
PKG_VARS+= SIGNALS_VERSION

include $(WS_MAKE_RULES)/common.mk

PROTO_JS_DIR= $(PROTO_DIR)/usr/share/lib/javascript/jet
RUNTIME_DIR=  $(PROTO_JS_DIR)/20
JET_LIBS_DIR= $(RUNTIME_DIR)/js/libs

$(BUILD_DIR)/.installed: $(SOURCE_DIR)/.prep
	$(RM) -r $(PROTO_JS_DIR)
	$(MKDIR) $(BUILD_DIR) $(RUNTIME_DIR)/css $(JET_LIBS_DIR)/oj \
	    $(JET_LIBS_DIR)/jquery
	$(CP) $(SOURCE_DIR)/package/CONTRIBUTING.md \
	    $(SOURCE_DIR)/package/LICENSE.txt $(SOURCE_DIR)/package/README.md \
	    $(SOURCE_DIR)/package/SECURITY.md \
	    $(SOURCE_DIR)/package/THIRDPARTYLICENSE.txt \
	    $(SOURCE_DIR)/package/package.json $(RUNTIME_DIR)
	$(CP) -r $(SOURCE_DIR)/package/dist/css/alta $(RUNTIME_DIR)/css/alta
	$(CP) -r $(SOURCE_DIR)/package/dist/js/libs/dnd-polyfill \
	    $(JET_LIBS_DIR)/dnd-polyfill
	$(CP) -r $(SOURCE_DIR)/package/dist/js/libs/jquery/jqueryui-amd-* \
	    $(JET_LIBS_DIR)/jquery
	$(CP) -r $(SOURCE_DIR)/package/dist/js/libs/oj/debug \
	    $(JET_LIBS_DIR)/oj/debug
	$(CP) -r $(SOURCE_DIR)/package/dist/js/libs/oj/min \
	    $(JET_LIBS_DIR)/oj/min
	$(CP) -r $(SOURCE_DIR)/package/dist/js/libs/oj/resources \
	    $(JET_LIBS_DIR)/oj/resources
	$(CP) $(SOURCE_DIR)/package/dist/js/libs/oj/checkpointManager.js \
	    $(SOURCE_DIR)/package/dist/js/libs/oj/ojL10n.js $(JET_LIBS_DIR)/oj
	$(CP) -r $(SOURCE_DIR)/package/dist/js/libs/touchr \
	    $(JET_LIBS_DIR)/touchr
	/usr/gnu/bin/find $(RUNTIME_DIR) -type f -name '*.map' -delete
	$(TOUCH) $@

install: $(BUILD_DIR)/.installed
