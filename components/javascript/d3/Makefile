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
# Copyright (c) 2017, 2026, Oracle and/or its affiliates.
#

include ../../../make-rules/shared-macros.mk

COMPONENT_NAME=		d3
COMPONENT_VERSION=	7.9.2
COMPONENT_PROJECT_URL=	https://d3js.org/
COMPONENT_SRC=		$(COMPONENT_NAME)-$(COMPONENT_VERSION)
COMPONENT_ARCHIVE=	$(COMPONENT_SRC).tgz
COMPONENT_ARCHIVE_HASH=	\
    sha256:f0c1d2c2479907a6e3265370d0fd715f7aef0f561cdd2b415df385ba7df9d1aa
COMPONENT_ARCHIVE_URL=	https://registry.npmjs.org/$(COMPONENT_NAME)/-/$(COMPONENT_ARCHIVE)
COMPONENT_BUGDB=	javascript/d3
COMPONENT_ANITYA_ID=	235320
COMPONENT_BAID=		473484

include $(WS_MAKE_RULES)/prep.mk
include $(WS_MAKE_RULES)/ips.mk

# By default, the pre-built d3 zip file will just unpack its files into
# the component directory. Change this so that the various other "gmake ..."
# targets work nicely.
UNPACK_ARGS =	-r $(COMPONENT_SRC)

publish:	download prep

test:		$(NO_TESTS)

system-test:    $(NO_TESTS)
