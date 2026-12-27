Name:           zsh-anatase
Summary:        Anatase zsh defaults and shell integrations
Version:        0.1.0
Release:        2%{?dist}
License:        MIT AND BSD-3-Clause AND GPL-2.0-only
%global debug_package %{nil}

%global powerlevel10k_commit 00919c410b0b831044202028b0d77caa1a3a2f5a
%global autosuggestions_commit 85919cd1ffa7d2d5412f6d3fe437ebdbeeec4fc5
%global highlighting_commit 018091c7374aaa1ff5dd352e9c180fbe3dcdab28
%global libgit2_commit 2ecf33948a4df9ef45a66c68b8ef24a5e60eaac6
%global libgit2_sha256 3b525577f524d12c2025cce91fbfca1b5cba0058e2b89ec003d7e912ea23ea8f
%global media_commit 145eb9fbc2f42ee408dacd9b22d8e6e0e553f83d

Source0:        https://github.com/romkatv/powerlevel10k/archive/%{powerlevel10k_commit}.tar.gz#/powerlevel10k-%{powerlevel10k_commit}.tar.gz
Source1:        https://github.com/zsh-users/zsh-autosuggestions/archive/%{autosuggestions_commit}.tar.gz#/zsh-autosuggestions-%{autosuggestions_commit}.tar.gz
Source2:        https://github.com/zsh-users/zsh-syntax-highlighting/archive/%{highlighting_commit}.tar.gz#/zsh-syntax-highlighting-%{highlighting_commit}.tar.gz
Source3:        https://github.com/romkatv/libgit2/archive/%{libgit2_commit}.tar.gz#/libgit2-%{libgit2_commit}.tar.gz
Source4:        anatase.sh
Source5:        https://raw.githubusercontent.com/romkatv/powerlevel10k-media/%{media_commit}/MesloLGS%20NF%20Regular.ttf#/MesloLGS-NF-%{media_commit}-Regular.ttf
Source6:        https://raw.githubusercontent.com/romkatv/powerlevel10k-media/%{media_commit}/MesloLGS%20NF%20Bold.ttf#/MesloLGS-NF-%{media_commit}-Bold.ttf
Source7:        https://raw.githubusercontent.com/romkatv/powerlevel10k-media/%{media_commit}/MesloLGS%20NF%20Italic.ttf#/MesloLGS-NF-%{media_commit}-Italic.ttf
Source8:        https://raw.githubusercontent.com/romkatv/powerlevel10k-media/%{media_commit}/MesloLGS%20NF%20Bold%20Italic.ttf#/MesloLGS-NF-%{media_commit}-Bold-Italic.ttf
Source9:        anatase-logo-mono.svg
Source10:       patch-meslo-anatase.py

BuildRequires:  cmake
BuildRequires:  fontforge
BuildRequires:  gcc-c++
BuildRequires:  git-core
BuildRequires:  make
BuildRequires:  tar
Requires:       zsh

%description
Anatase zsh plugins and shell integrations.

%prep
%setup -q -c -T
mkdir powerlevel10k zsh-autosuggestions zsh-syntax-highlighting
tar -xzf %{SOURCE0} --strip-components=1 -C powerlevel10k
tar -xzf %{SOURCE1} --strip-components=1 -C zsh-autosuggestions
tar -xzf %{SOURCE2} --strip-components=1 -C zsh-syntax-highlighting
cp -p powerlevel10k/LICENSE LICENSE.powerlevel10k
cp -p powerlevel10k/gitstatus/LICENSE LICENSE.gitstatus
cp -p zsh-autosuggestions/LICENSE LICENSE.zsh-autosuggestions
cp -p zsh-syntax-highlighting/COPYING.md LICENSE.zsh-syntax-highlighting
tar -xOf %{SOURCE3} libgit2-%{libgit2_commit}/COPYING > LICENSE.libgit2
sed -i \
    -e 's/^libgit2_version=.*/libgit2_version="%{libgit2_commit}"/' \
    -e 's/^libgit2_sha256=.*/libgit2_sha256="%{libgit2_sha256}"/' \
    powerlevel10k/gitstatus/build.info
install -Dm0644 %{SOURCE3} powerlevel10k/gitstatus/deps/libgit2-%{libgit2_commit}.tar.gz
sed -i 's/gitstatus_ldflags="$gitstatus_ldflags ${static_pie:--static}"/gitstatus_ldflags="$gitstatus_ldflags"/g' powerlevel10k/gitstatus/build

%build
cd powerlevel10k/gitstatus
mkdir -p .tmp
TMPDIR="$PWD/.tmp" ./build -m %{_target_cpu}

%install
install -dm0755 %{buildroot}%{_datadir}/anatase/zsh
install -dm0755 %{buildroot}%{_datadir}/fonts/anatase
cp -a powerlevel10k zsh-autosuggestions zsh-syntax-highlighting %{buildroot}%{_datadir}/anatase/zsh/
install -Dm0644 %{SOURCE4} %{buildroot}%{_datadir}/anatase/zsh/anatase.sh
fontforge -script %{SOURCE10} %{SOURCE5} %{SOURCE9} %{buildroot}%{_datadir}/fonts/anatase/MesloLGS-NF-Regular.ttf
fontforge -script %{SOURCE10} %{SOURCE6} %{SOURCE9} %{buildroot}%{_datadir}/fonts/anatase/MesloLGS-NF-Bold.ttf
fontforge -script %{SOURCE10} %{SOURCE7} %{SOURCE9} %{buildroot}%{_datadir}/fonts/anatase/MesloLGS-NF-Italic.ttf
fontforge -script %{SOURCE10} %{SOURCE8} %{SOURCE9} %{buildroot}%{_datadir}/fonts/anatase/MesloLGS-NF-Bold-Italic.ttf
rm -rf %{buildroot}%{_datadir}/anatase/zsh/powerlevel10k/gitstatus/.tmp
rm -f %{buildroot}%{_datadir}/anatase/zsh/powerlevel10k/gitstatus/deps/*.tar.gz

find %{buildroot}%{_datadir}/anatase/zsh -type d -exec chmod 0755 {} +
find %{buildroot}%{_datadir}/anatase/zsh -type f -exec chmod 0644 {} +
find %{buildroot}%{_datadir}/fonts/anatase -type f -exec chmod 0644 {} +
chmod 0755 %{buildroot}%{_datadir}/anatase/zsh/powerlevel10k/gitstatus/usrbin/gitstatusd

%files
%license LICENSE.powerlevel10k
%license LICENSE.gitstatus
%license LICENSE.libgit2
%license LICENSE.zsh-autosuggestions
%license LICENSE.zsh-syntax-highlighting
%{_datadir}/anatase/zsh/
%{_datadir}/fonts/anatase/

%changelog
