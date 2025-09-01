%global debug_package %{nil}
%global __requires_exclude_from %{_libdir}/beeper/.*
%global __provides_exclude_from %{_libdir}/beeper/.*

Name:           beeper
Version:        4.1.145
Release:        1%{?dist}
Summary:        A unified messaging app.
License:        Proprietary and GPLv3
URL:            https://www.beeper.com/
Source0:        beeper-%{version}.tar.gz
BuildArch:      x86_64

%description
Beeper is a unified messaging app that connects to all your chats.

%prep
%setup -q -n beeper

%install
# Main application directory
mkdir -p %{buildroot}%{_libdir}/beeper
cp -a * %{buildroot}%{_libdir}/beeper/

# The AppRun script is an executable, let's keep it that way
chmod +x %{buildroot}%{_libdir}/beeper/AppRun

# Symlink the main executable to a standard path
mkdir -p %{buildroot}%{_bindir}
ln -s %{_libdir}/beeper/AppRun %{buildroot}%{_bindir}/beeper

# Install the desktop file, correcting the Icon path
mkdir -p %{buildroot}%{_datadir}/applications/
cat > %{buildroot}%{_datadir}/applications/%{name}.desktop << EOF
[Desktop Entry]
Name=Beeper
Exec=%{_bindir}/beeper --no-sandbox %U
Terminal=false
Type=Application
Icon=%{name}
StartupWMClass=Beeper
X-AppImage-Version=%{version}
Comment=The ultimate messaging app
MimeType=x-scheme-handler/beeper;
Categories=Network;
EOF

# Install icon
mkdir -p %{buildroot}%{_datadir}/icons/hicolor/512x512/apps/
cp %{buildroot}%{_libdir}/beeper/beepertexts.png %{buildroot}%{_datadir}/icons/hicolor/512x512/apps/%{name}.png


%files
%{_bindir}/beeper
%{_datadir}/applications/%{name}.desktop
%{_datadir}/icons/hicolor/512x512/apps/%{name}.png
%dir %{_libdir}/beeper
%{_libdir}/beeper/*

%changelog
* Sat Aug 30 2025 Nam <nam@fedora> - 4.1.145-1
- Initial RPM package for Beeper.
