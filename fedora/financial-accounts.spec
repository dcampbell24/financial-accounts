Name:          financial-accounts
Version:       0.4.1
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
BuildRequires: fontconfig-devel
BuildRequires: freetype-devel

Requires: glibc
Requires: hicolor-icon-theme

%global _description %{expand:
Application for tracking your finances}

%description %_description

%define toolchain clang
%prep
%setup -q -n financial-accounts

%build
RUST_MIN_STACK=2147483648 cargo build --release

./target/release/financial-accounts --man

%install
install -Dm755 "target/release/financial-accounts" -t "%{buildroot}%{_bindir}"
install -Dm644 "icons/financial-accounts.svg" "%{buildroot}%{_datadir}/icons/hicolor/scalable/apps/financial-accounts.svg"
install -Dm644 "financial-accounts.1" -t "%{buildroot}%{_mandir}/man1"
install -Dm644 "financial-accounts.desktop" -t "%{buildroot}%{_datadir}/applications"

%files
%{_bindir}/financial-accounts
%{_datadir}/applications/financial-accounts.desktop
%{_datadir}/icons/hicolor/scalable/apps/financial-accounts.svg
%{_mandir}/man1/financial-accounts.1.gz
%license LICENSE-APACHE
%license LICENSE-MIT
%doc README.md

%changelog
%autochangelog

%check
desktop-file-validate %{buildroot}/%{_datadir}/applications/financial-accounts.desktop
