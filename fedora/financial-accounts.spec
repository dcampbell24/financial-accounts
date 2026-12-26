Name:          financial-accounts-copenhagen
Version:       0.4.2
Release:       1%{?dist}
Summary:       Application for tracking your finances
License:       MIT OR Apache-2.0
URL:           https://codeberg.org/dcampbell/financial-accounts
Source0:       https://codeberg.org/dcampbell/financial-accounts/archive/v%{version}.tar.gz
BuildRequires: clang
BuildRequires: llvm
BuildRequires: mold
BuildRequires: cargo
BuildRequires: libappstream-glib
BuildRequires: desktop-file-utils

Requires:      glibc
Requires:      hicolor-icon-theme
Requires:      openssl

%global _description %{expand:
Application for tracking your finances}

%description %_description

%define toolchain clang
%prep
%setup -q -n hnefatafl

%build
sed -i 's/cargo-/fedora-/' src/lib.rs;

RUST_MIN_STACK=2147483648 cargo build --release

./target/release/taflzero --man --username ""
./target/release/hnefatafl-client --man
./target/release/hnefatafl-server --man
./target/release/hnefatafl-text-protocol --man

sed -i 's/games/bin/' packages/hnefatafl-ai-attacker.service
sed -i 's/games/bin/' packages/hnefatafl-ai-defender.service
sed -i 's/games/bin/' packages/hnefatafl.service
sed -i 's/Exec=hnefatafl-client/Exec=hnefatafl-client --ascii/' packages/hnefatafl-client.desktop

%install
install -Dm755 "target/release/taflzero" -t "%{buildroot}%{_bindir}"
install -Dm755 "target/release/hnefatafl-client" -t "%{buildroot}%{_bindir}"
install -Dm755 "target/release/hnefatafl-server" -t "%{buildroot}%{_bindir}"
install -Dm755 "target/release/hnefatafl-text-protocol" -t "%{buildroot}%{_bindir}"
install -Dm644 "packages/hnefatafl.service" -t "%{buildroot}%{_unitdir}"
install -Dm644 "packages/hnefatafl-ai-attacker.service" -t "%{buildroot}%{_unitdir}"
install -Dm644 "packages/hnefatafl-ai-defender.service" -t "%{buildroot}%{_unitdir}"
install -Dm644 "website/src/images/helmet.svg" "%{buildroot}%{_datadir}/icons/hicolor/scalable/apps/org.hnefatafl.hnefatafl_client.svg"
install -Dm644 "taflzero.1" -t "%{buildroot}%{_mandir}/man1"
install -Dm644 "hnefatafl-client.1" -t "%{buildroot}%{_mandir}/man1"
install -Dm644 "hnefatafl-server.1" -t "%{buildroot}%{_mandir}/man1"
install -Dm644 "hnefatafl-text-protocol.1" -t "%{buildroot}%{_mandir}/man1"
install -Dm644 "packages/hnefatafl-client.desktop" -t "%{buildroot}%{_datadir}/applications"
install -Dm644 "packages/org.hnefatafl.hnefatafl_client.metainfo.xml" -t "%{buildroot}%{_metainfodir}"
install -Dm644 "%{SOURCE1}" -t "%{buildroot}%{_datadir}/taflzero"
install -Dm644 "%{SOURCE2}" -t "%{buildroot}%{_datadir}/taflzero"

%files
%{_bindir}/hnefatafl-client
%{_bindir}/hnefatafl-server
%{_bindir}/hnefatafl-text-protocol
%{_bindir}/taflzero
%{_datadir}/taflzero/copenhagen-T10-15x192-step673949.onnx
%{_datadir}/taflzero/tablut9x9.onnx
%{_unitdir}/hnefatafl-ai-attacker.service
%{_unitdir}/hnefatafl-ai-defender.service
%{_unitdir}/hnefatafl.service
%{_datadir}/applications/hnefatafl-client.desktop
%{_datadir}/icons/hicolor/scalable/apps/org.hnefatafl.hnefatafl_client.svg
%{_mandir}/man1/hnefatafl-client.1.gz
%{_mandir}/man1/hnefatafl-server.1.gz
%{_mandir}/man1/hnefatafl-text-protocol.1.gz
%{_mandir}/man1/taflzero.1.gz
%{_metainfodir}/org.hnefatafl.hnefatafl_client.metainfo.xml
%license LICENSES/AGPL-3.0-or-later.txt
%doc README.md

%changelog
%autochangelog

%check
desktop-file-validate %{buildroot}/%{_datadir}/applications/hnefatafl-client.desktop
appstream-util validate-relax --nonet %{buildroot}%{_metainfodir}/*.metainfo.xml
