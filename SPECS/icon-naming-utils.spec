Name:           icon-naming-utils
Version:        0.8.90
Release:        1%{?dist}
Summary:        A script to handle icon names in desktop icon themes
Summary(ru):    Скрипт для обработки имён иконок в темах рабочего стола

License:        GPL-2.0-only
URL:            http://tango.freedesktop.org/Standard_Icon_Naming_Specification
Source0:        http://tango.freedesktop.org/releases/%{name}-%{version}.tar.bz2
Patch0:         https://src.fedoraproject.org/rpms/icon-naming-utils/raw/rawhide/f/icon-naming-utils-0.8.7-paths.patch

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

BuildRequires:  automake
BuildRequires:  make
BuildRequires:  perl
BuildRequires:  perl(XML::Simple)

%description
A script for creating a symlink mapping for deprecated icon names to the new
Icon Naming Specification names, for desktop icon themes.

%description -l ru
Скрипт для создания сопоставления (через символические ссылки) устаревших
имён иконок с новыми именами по спецификации Icon Naming Specification
для тем иконок рабочего стола.

%prep
%setup -q
%patch -P0 -p1 -b .paths

%build
# RU: Патч paths правит Makefile.am, поэтому требуется регенерация autotools-файлов.
# EN: The paths patch adjusts Makefile.am, so autotools files must be regenerated.
autoreconf
%configure
%make_build

%install
%make_install

# RU: Удаляем лишний -uninstalled.pc.
# EN: Remove the extra -uninstalled.pc.
rm -f %{buildroot}%{_datadir}/pkgconfig/icon-naming-utils-uninstalled.pc


%files
%license COPYING
%doc AUTHORS README
%{_bindir}/icon-name-mapping
%{_datadir}/icon-naming-utils/
%{_datadir}/pkgconfig/icon-naming-utils.pc

%changelog
* Mon Feb 02 2026 NiceOS Team <niceos@ncsgp.ru> - 0.8.90-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
