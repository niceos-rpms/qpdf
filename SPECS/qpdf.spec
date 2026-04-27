Name:           qpdf
Version:        11.10.1
Release:        1%{?dist}
Summary:        qpdf library and tools for working with PDF files
Summary(ru):    qpdf — библиотека и утилиты для работы с PDF-файлами
License:        Apache-2.0 OR Artistic-2.0
URL:            https://qpdf.sourceforge.io/
Source0:        https://github.com/%{name}/%{name}/releases/download/v%{version}/%{name}-%{version}.tar.gz
Source1:        https://github.com/%{name}/%{name}/releases/download/v%{version}/%{name}-%{version}-doc.zip

Patch1:         https://src.fedoraproject.org/rpms/qpdf/raw/rawhide/f/qpdf-relax.patch

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  cmake
BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  gnutls-devel
BuildRequires:  libjpeg-turbo-devel
BuildRequires:  perl
BuildRequires:  perl(Carp)
BuildRequires:  perl(Config)
BuildRequires:  perl(constant)
BuildRequires:  perl(Cwd)
BuildRequires:  perl(Digest::MD5)
BuildRequires:  perl(Digest::SHA)
BuildRequires:  perl(File::Basename)
BuildRequires:  perl(File::Compare)
BuildRequires:  perl(File::Copy)
BuildRequires:  perl(File::Find)
BuildRequires:  perl(File::Spec)
BuildRequires:  perl(FileHandle)
BuildRequires:  perl(IO::Handle)
BuildRequires:  perl(IO::Select)
BuildRequires:  perl(IO::Socket)
BuildRequires:  perl(POSIX)
BuildRequires:  perl(strict)
BuildRequires:  unzip
BuildRequires:  zlib-devel

Requires:       %{name}-libs%{?_isa} = %{version}-%{release}

%description
QPDF is a library and a set of tools for working with PDF files. It can split,
merge, encrypt, and decrypt PDF documents. QPDF supports PDF versions 1.0–1.7
and can be used both from the command line and from applications via the library.

%description -l ru
QPDF — библиотека и набор инструментов для работы с PDF-файлами. Позволяет
разделять и объединять документы, выполнять шифрование и расшифровку. Поддерживает
версии PDF 1.0–1.7 и может использоваться как из командной строки, так и из
программ через библиотеку.

%package        libs
Summary:        Libraries for working with PDF documents provided by qpdf
Summary(ru):    Библиотеки для работы с PDF-документами, предоставляемые qpdf

%description -n %{name}-libs
Shared libraries for working with PDF files, provided by qpdf. These libraries
are required to run software that links against qpdf.

%description -l ru -n %{name}-libs
Разделяемые библиотеки для работы с PDF-файлами, поставляемые qpdf. Необходимы
для запуска программ, использующих qpdf через линковку.

%package        devel
Summary:        Development files for qpdf library
Summary(ru):    Файлы разработки для библиотеки qpdf
Requires:       %{name}-libs%{?_isa} = %{version}-%{release}

%description -n %{name}-devel
Development files for the qpdf library, including header files and build system
metadata required to compile software against qpdf.

%description -l ru -n %{name}-devel
Файлы разработки для библиотеки qpdf, включая заголовочные файлы и метаданные
сборочной системы, необходимые для компиляции программ с qpdf.

%package        doc
Summary:        Documentation for the qpdf package
Summary(ru):    Документация для пакета qpdf
BuildArch:      noarch
Requires:       %{name}-libs = %{version}-%{release}

%description -n %{name}-doc
Documentation for qpdf, including user guides and reference materials.

%description -l ru -n %{name}-doc
Документация для qpdf, включая руководства пользователя и справочные материалы.

%prep
%setup -q
%patch -P1 -p1 -b .relax
unzip %{SOURCE1}

%build
%cmake \
    -DBUILD_STATIC_LIBS=0 \
    -DREQUIRE_CRYPTO_GNUTLS=1 \
    -DUSE_IMPLICIT_CRYPTO=0 \
    -DSHOW_FAILED_TEST_OUTPUT=1
%cmake_build

%install
%cmake_install

# RU: Установка PDF-руководства из распакованного архива документации.
# EN: Install the PDF manual from the unpacked documentation archive.
install -d %{buildroot}%{_pkgdocdir}
install -m 0644 %{name}-%{version}-doc/%{name}-manual.pdf %{buildroot}%{_pkgdocdir}/%{name}-manual.pdf

%check
%ctest

%post -n %{name}-libs -p /sbin/ldconfig
%postun -n %{name}-libs -p /sbin/ldconfig

%files
%{_bindir}/fix-qdf
%{_bindir}/qpdf
%{_bindir}/zlib-flate
%{_mandir}/man1/*

%files libs
%license Artistic-2.0 LICENSE.txt NOTICE.md
%doc ChangeLog README.md TODO.md
%{_libdir}/libqpdf.so.29
%{_libdir}/libqpdf.so.29.*

%files devel
%doc examples/*.c examples/*.cc
%{_includedir}/qpdf/
%{_libdir}/libqpdf.so
%{_libdir}/pkgconfig/libqpdf.pc
%{_libdir}/cmake/qpdf/

%files doc
%doc %{_pkgdocdir}/qpdf-manual.pdf
%{_docdir}/%{name}/*

%changelog
* Tue Jan 20 2026 NiceOS Team <niceos@ncsgp.ru> - 11.10.1-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
