Name:           flutter-daemon-sailjail
Version:        0.0.1
Release:        1
Summary:        Sailjail permission for flutter_daemon background sync
License:        LGPL-3.0-only
URL:            https://github.com/MrCyjaneK/flutter_daemon
Source0:        %{name}-%{version}.tar.bz2
BuildArch:      noarch
Requires:       sailjail

%description
Permission file for apps that schedule background sync with flutter_daemon.
Several apps can depend on this package. Each one still gets its own
systemd user timer, named after its executable.

%prep
%setup -q

%build

%install
install -D -m 644 sailjail/FlutterDaemon.permission \
  %{buildroot}%{_sysconfdir}/sailjail/permissions/FlutterDaemon.permission

%files
%{_sysconfdir}/sailjail/permissions/FlutterDaemon.permission
