%define url_ver %(echo %{version} | cut -d. -f 1,2)

Summary:	A handy file search tool
Name:		catfish
Version:	4.20.2
Release:	1
Group:		File tools
License:	GPLv2+
Url:		https://docs.xfce.org/apps/catfish/start
Source0:	https://archive.xfce.org/src/apps/catfish/%{url_ver}/%{name}-%{version}.tar.bz2
BuildArch:	noarch
BuildRequires:	meson
BuildRequires:	gettext
BuildRequires:	intltool
BuildRequires:	desktop-file-utils
BuildRequires:	pkgconfig(python3)
BuildRequires:	pkgconfig(gtk+-3.0)
BuildRequires:	pkgconfig(libxfconf-0)
BuildRequires:	python%{pyver}dist(python-distutils-extra)
BuildRequires:	pkgconfig(pygobject-3.0)
BuildRequires:	python%{pyver}dist(pygobject)
BuildRequires:	python-gi
BuildRequires:	python-dbus
BuildRequires:	python-pexpect

Requires:	python-pexpect
Requires:	python-pyxdg
Requires:	python-dbus
Requires:	(mlocate or plocate)
Requires:	findutils

%description
A handy file searching tool for linux. Basically it is a
frontend for different search engines (daemons) which
provides a unified interface. The interface is intentionally
lightweight and simple, using only GTK+ 3. You can configure
it to your needs by using several command line options.

%prep
%autosetup -p1

%build
%meson
%meson_build

%install
%meson_install

# handle docs in files section
rm -rf %{buildroot}%{_docdir}

%find_lang %{name}

%files -f %{name}.lang
%doc AUTHORS README*
%{_bindir}/%{name}
%{_datadir}/applications/org.xfce.Catfish.desktop
%{_datadir}/metainfo/catfish.appdata.xml
%{_datadir}/%{name}/
%{_iconsdir}/hicolor/scalable/apps/*.svg
%{_mandir}/man1/%{name}.1*
%{python_sitelib}/%{name}/
%{python_sitelib}/%{name}_lib/
%{_iconsdir}/hicolor/*x*/apps/org.xfce.catfish.*
