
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
# Only our own files: the directories belong to other packages (sudo's /etc/sudoers.d has other permissions, and
# claiming it here stops the two installing together)
%config(noreplace) %{_sysconfdir}/NetworkManager/conf.d/10-globally-managed-devices.conf
%config(noreplace) %{_sysconfdir}/geoclue/conf.d/99-beacondb.conf
%config(noreplace) %{_sysconfdir}/gtk-4.0/settings.ini
%config(noreplace) %{_sysconfdir}/netplan/01-network-manager-all.yml
%config(noreplace) %{_sysconfdir}/skel/.inputrc
%config(noreplace) %{_sysconfdir}/sudoers.d/pwfeedback
%{_prefix}/lib/environment.d/50-oculus-gtk-portal.conf
%{_datadir}/accountsservice/interfaces/io.elementary.pantheon.AccountsService.xml
%{_datadir}/apparmor/extra-profiles/bwrap-userns-restrict-patched
%{_datadir}/applications/sessioninstaller.desktop
%{_datadir}/dbus-1/interfaces/io.elementary.pantheon.AccountsService.xml
%{_datadir}/glib-2.0/schemas/default-settings.gschema.override
%{_datadir}/polkit-1/actions/io.elementary.pantheon.AccountsService.policy

%changelog
%autochangelog
