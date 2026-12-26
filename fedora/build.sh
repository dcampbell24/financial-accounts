#!/bin/bash

rpmbuild -ba fininacial-accounts.spec
rpmlint --verbose fininacial-accounts.spec ../RPMS/x86_64/fininacial-accounts-0.4.1-1.fc45.x86_64.rpm
copr-cli build fininacial-accounts ~/rpmbuild/SRPMS/fininacial-accounts-0.4.1-1.fc45.src.rpm
