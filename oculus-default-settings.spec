
%global debug_package %{nil}
Name:           oculus-default-settings
Version:        27.0
Release:        %autorelease -b 11
Summary:        Default settings of Oculus Desktop
License:        GPL-3.0-or-later
URL:            https://github.com/oculus-desktop/oculus-default-settings
# This spec lives in the source repository; the archive is "git archive" of the released commit
Source0:        %{name}-%{version}.tar.gz

BuildRequires:  meson
BuildRequires:  gcc
BuildRequires:  vala
BuildRequires:  gettext
BuildRequires:  desktop-file-utils
BuildRequires:  libappstream-glib
BuildRequires:  sassc
BuildRequires:  git
BuildRequires:  pkgconfig(accountsservice)
BuildRequires:  pkgconfig(dbus-1)
BuildRequires:  pkgconfig(polkit-gobject-1)
BuildRequires:  pkgconfig(systemd)

%description
Default settings and configuration files of Oculus Desktop.

It originated at elementary OS (https://github.com/elementary/default-settings)
and is now maintained by Oculus Desktop.

%prep
%autosetup

%build
%meson
%meson_build

%install
%meson_install
# No %%check: the repository has no tests

%files
%license LICENSE
%config(noreplace) %{_sysconfdir}/NetworkManager/
%config(noreplace) %{_sysconfdir}/geoclue/
%config(noreplace) %{_sysconfdir}/gtk-4.0/
%config(noreplace) %{_sysconfdir}/netplan/
%config(noreplace) %{_sysconfdir}/skel/.inputrc
%config(noreplace) %{_sysconfdir}/sudoers.d/
%{_prefix}/lib/environment.d/
%{_datadir}/accountsservice/
%{_datadir}/apparmor/
%{_datadir}/applications/sessioninstaller.desktop
%{_datadir}/dbus-1/interfaces/
%{_datadir}/glib-2.0/schemas/default-settings.gschema.override
%{_datadir}/polkit-1/actions/io.elementary.pantheon.AccountsService.policy

%changelog
%autochangelog
