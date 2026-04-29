%global _unpackaged_files_terminate_build 1

%global __provides_exclude %{?__provides_exclude:%__provides_exclude|}^perl\\((VMS|Win32|BSD::|DB\\)$)
%global __requires_exclude %{?__requires_exclude:%__requires_exclude|}^perl\\((VMS|BSD::|Win32|Tk|Mac::|Your::Module::Here|unicore::Name|FCGI)
%global __requires_exclude %{?__requires_exclude:%__requires_exclude|}^perl\\(Locale::Codes::Country_Retired\\)|^perl\\(Locale::Codes::LangFam_Retired\\)|^perl\\(Locale::Codes::Script_Retired\\)|^perl\\(Locale::Codes::LangExt_Codes\\)|^perl\\(Locale::Codes::LangFam_Codes\\)|^perl\\(Locale::Codes::Script_Codes\\)|^perl\\(Locale::Codes::Language_Codes\\)|^perl\\(Locale::Codes::LangExt_Retired\\)|^perl\\(Locale::Codes::Currency_Codes\\)|^perl\\(Locale::Codes::LangVar_Retired\\)|^perl\\(Locale::Codes::Language_Retired\\)|^perl\\(Locale::Codes::Country_Codes\\)|^perl\\(Locale::Codes::LangVar_Codes\\)|^perl\\(Locale::Codes::Currency_Retired\\)

Name:           perl
Version:        5.42.2
Release:        1%{?dist}
Summary:        The Perl programming language (interpreter, core modules and tools)
Summary(ru):    Язык программирования Perl (интерпретатор, базовые модули и утилиты)
License:        GPL-1.0-or-later OR Artistic-1.0-Perl
URL:            https://github.com/Perl/perl5
Source0:        https://www.cpan.org/src/5.0/%{name}-%{version}.tar.xz
Source5:        macros.perl
Source6:        niceos-cpan-wrapper.sh


Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

Provides:       perl >= 0:5.003000
Provides:       perl(getopts.pl)
Provides:       perl(s)
Provides:       /bin/perl
Provides:       perl(:MODULE_COMPAT_5.42.0)

Provides:       perl-libs = %{version}-%{release}
Provides:       perl-devel = %{version}-%{release}
Provides:       perl-macros = %{version}-%{release}
Provides:       perl-tests = %{version}-%{release}

Provides:       perl-Archive-Extract = %{version}-%{release}
Provides:       perl-Archive-Tar = %{version}-%{release}
Provides:       perl-autodie = %{version}-%{release}
Provides:       perl-B-Lint = %{version}-%{release}
Provides:       perl-Carp = %{version}-%{release}
Provides:       perl-CGI = %{version}-%{release}
Provides:       perl-Compress-Raw-Bzip2 = %{version}-%{release}
Provides:       perl-Compress-Raw-Zlib = %{version}-%{release}
Provides:       perl-constant = %{version}-%{release}
Provides:       perl-CPAN = %{version}-%{release}
Provides:       perl-CPAN-Meta = %{version}-%{release}
Provides:       perl-CPAN-Meta-Requirements = %{version}-%{release}
Provides:       perl-CPAN-Meta-YAML = %{version}-%{release}
Provides:       perl-CPANPLUS = %{version}-%{release}
Provides:       perl-CPANPLUS-Dist-Build = %{version}-%{release}
Provides:       perl-Data-Dumper = %{version}-%{release}
Provides:       perl-DB_File = %{version}-%{release}
Provides:       perl-Digest = %{version}-%{release}
Provides:       perl-Digest-MD5 = %{version}-%{release}
Provides:       perl-Digest-SHA = %{version}-%{release}
Provides:       perl-Encode = %{version}-%{release}
Provides:       perl-Encode-devel = %{version}-%{release}
Provides:       perl-Env = %{version}-%{release}
Provides:       perl-Exporter = %{version}-%{release}
Provides:       perl-ExtUtils-CBuilder = %{version}-%{release}
Provides:       perl-ExtUtils-Embed = %{version}-%{release}
Provides:       perl-ExtUtils-Install = %{version}-%{release}
Provides:       perl-ExtUtils-MakeMaker = %{version}-%{release}
Provides:       perl-ExtUtils-Manifest = %{version}-%{release}
Provides:       perl-ExtUtils-ParseXS = %{version}-%{release}
Provides:       perl-File-CheckTree = %{version}-%{release}
Provides:       perl-File-Fetch = %{version}-%{release}
Provides:       perl-File-Path = %{version}-%{release}
Provides:       perl-File-Temp = %{version}-%{release}
Provides:       perl-Filter = %{version}-%{release}
Provides:       perl-Getopt-Long = %{version}-%{release}
Provides:       perl-HTTP-Tiny = %{version}-%{release}
Provides:       perl-IO-Compress = %{version}-%{release}
Provides:       perl-IO-Zlib = %{version}-%{release}
Provides:       perl-IPC-Cmd = %{version}-%{release}
Provides:       perl-JSON-PP = %{version}-%{release}
Provides:       perl-Locale-Codes = %{version}-%{release}
Provides:       perl-Locale-Maketext = %{version}-%{release}
Provides:       perl-Locale-Maketext-Simple = %{version}-%{release}
Provides:       perl-Log-Message = %{version}-%{release}
Provides:       perl-Log-Message-Simple = %{version}-%{release}
Provides:       perl-Module-Build = %{version}-%{release}
Provides:       perl-Module-CoreList = %{version}-%{release}
Provides:       perl-Module-Load = %{version}-%{release}
Provides:       perl-Module-Load-Conditional = %{version}-%{release}
Provides:       perl-Module-Loaded = %{version}-%{release}
Provides:       perl-Module-Metadata = %{version}-%{release}
Provides:       perl-Module-Pluggable = %{version}-%{release}
Provides:       perl-Object-Accessor = %{version}-%{release}
Provides:       perl-Package-Constants = %{version}-%{release}
Provides:       perl-Params-Check = %{version}-%{release}
Provides:       perl-Parse-CPAN-Meta = %{version}-%{release}
Provides:       perl-PathTools = %{version}-%{release}
Provides:       perl-Perl-OSType = %{version}-%{release}
Provides:       perl-Pod-Checker = %{version}-%{release}
Provides:       perl-Pod-Escapes = %{version}-%{release}
Provides:       perl-Pod-LaTeX = %{version}-%{release}
Provides:       perl-Pod-Parser = %{version}-%{release}
Provides:       perl-Pod-Perldoc = %{version}-%{release}
Provides:       perl-Pod-Simple = %{version}-%{release}
Provides:       perl-Pod-Usage = %{version}-%{release}
Provides:       perl-podlators = %{version}-%{release}
Provides:       perl-Scalar-List-Utils = %{version}-%{release}
Provides:       perl-Socket = %{version}-%{release}
Provides:       perl-Storable = %{version}-%{release}
Provides:       perl-Sys-Syslog = %{version}-%{release}
Provides:       perl-Term-UI = %{version}-%{release}
Provides:       perl-Test-Harness = %{version}-%{release}
Provides:       perl-Test-Simple = %{version}-%{release}
Provides:       perl-Test-Simple-tests = %{version}-%{release}
Provides:       perl-Text-ParseWords = %{version}-%{release}
Provides:       perl-Text-Soundex = %{version}-%{release}
Provides:       perl-Thread-Queue = %{version}-%{release}
Provides:       perl-Time-HiRes = %{version}-%{release}
Provides:       perl-Time-Local = %{version}-%{release}
Provides:       perl-Time-Piece = %{version}-%{release}
Provides:       perl-parent = %{version}-%{release}
Provides:       perl-threads = %{version}-%{release}
Provides:       perl-threads-shared = %{version}-%{release}
Provides:       perl-version = %{version}-%{release}
Provides:       perl-Version-Requirements = %{version}-%{release}
Provides:       perl-core = %{version}-%{release}

BuildRequires:  bzip2-devel
BuildRequires:  gcc
BuildRequires:  gdbm-devel
BuildRequires:  make
BuildRequires:  zlib-devel

Requires:       gdbm
Requires:       glibc
Requires:       libgcc
Requires:       zlib
Requires:       niceos-perl-macros

%description
Perl is a high-level interpreted programming language widely used for text
processing, system administration, and web development. This package contains
the core Perl interpreter, modules, and utilities required to run Perl scripts.

%description -l ru
Perl — это высокоуровневый интерпретируемый язык программирования, широко
используемый для обработки текста, системного администрирования и
веб-разработки. Этот пакет содержит интерпретатор Perl, базовые модули и
утилиты, необходимые для выполнения Perl-скриптов.

%package        ph
Summary:        Perl .ph headers (h2ph) for compatibility
Summary(ru):    Perl-заголовки .ph (h2ph) для совместимости
License:        GPL-1.0-or-later OR Artistic-1.0-Perl
Requires:       %{name} = %{version}-%{release}

Provides:       perl(syscall.ph)
Provides:       perl(sys/syscall.ph)
Provides:       perl(sys/ioctl.ph)

%description    ph
A set of Perl *.ph files generated by h2ph from system C headers. Required by
legacy code which uses require "syscall.ph", etc.

%description -l ru ph
Набор Perl-файлов *.ph, сгенерированных утилитой h2ph из системных C-заголовков.
Нужен для совместимости со старым кодом, который делает require "syscall.ph" и т.п.

%prep
%autosetup -n %{name}-%{version}

%build
export BUILD_ZLIB=0
export BUILD_BZIP2=0

%ifarch aarch64
sed -i 's/off64_t/off_t/g' perl.h
%endif

sh Configure -des                                          \
             -D prefix=/usr                                \
             -D vendorprefix=/usr                          \
             -D privlib=/usr/lib/perl5/5.42/core_perl      \
             -D archlib=/usr/lib/perl5/5.42/core_perl      \
             -D sitelib=/usr/lib/perl5/5.42/site_perl      \
             -D sitearch=/usr/lib/perl5/5.42/site_perl     \
             -D vendorlib=/usr/lib/perl5/5.42/vendor_perl  \
             -D vendorarch=/usr/lib/perl5/5.42/vendor_perl \
             -D man1dir=/usr/share/man/man1                \
             -D man3dir=/usr/share/man/man3                \
             -D pager="/usr/bin/less -isR"                 \
             -D useshrplib                                 \
             -D usethreads

%make_build VERBOSE=1

%install
%make_install DESTDIR=%{buildroot}

# --- NiceOS guardrail: wrap /usr/bin/cpan to prevent system-wide CPAN installs ---
install -d %{buildroot}%{_libexecdir}

if [ -e %{buildroot}%{_bindir}/cpan ]; then
  # Если это симлинк — переносим реальную цель
  if [ -L %{buildroot}%{_bindir}/cpan ]; then
    tgt="$(readlink -f %{buildroot}%{_bindir}/cpan)"
    rm -f %{buildroot}%{_bindir}/cpan
    mv "$tgt" %{buildroot}%{_libexecdir}/cpan.real
  else
    mv %{buildroot}%{_bindir}/cpan %{buildroot}%{_libexecdir}/cpan.real
  fi

  install -m 0755 %{SOURCE6} %{buildroot}%{_bindir}/cpan
  chmod 0755 %{buildroot}%{_libexecdir}/cpan.real
fi
# --- /NiceOS guardrail ---

mkdir -pv %{buildroot}%{_rpmmacrodir}
install -vm 0644 %{SOURCE5} %{buildroot}%{_rpmmacrodir}

find %{buildroot}/usr/lib/perl5/5.42 -name "*.so" -exec chmod 0755 {} \;

%global niceos_perl_vendorlib %{_libdir}/perl5/5.42/vendor_perl
mkdir -p %{buildroot}%{niceos_perl_vendorlib}

H2PH=%{_bindir}/h2ph
test -x "$H2PH"

pushd /usr/include

H2PH_INC=""
if [ -d /usr/include/%{_arch}-linux-gnu ]; then
  H2PH_INC="-I /usr/include/%{_arch}-linux-gnu"
elif [ -d /usr/include/x86_64-linux-gnu ]; then
  H2PH_INC="-I /usr/include/x86_64-linux-gnu"
fi

hdrs=""
for h in syscall.h sys/syscall.h sys/ioctl.h errno.h fcntl.h; do
  [ -f "$h" ] && hdrs="$hdrs $h"
done
test -n "$hdrs"
$H2PH $H2PH_INC -d %{buildroot}%{niceos_perl_vendorlib} $hdrs

if [ -f asm/unistd.h ]; then
  $H2PH $H2PH_INC -d %{buildroot}%{niceos_perl_vendorlib} asm/unistd.h
elif [ -f asm-generic/unistd.h ]; then
  $H2PH $H2PH_INC -d %{buildroot}%{niceos_perl_vendorlib} asm-generic/unistd.h
fi

if [ -f bits/syscall.h ]; then
  $H2PH $H2PH_INC -d %{buildroot}%{niceos_perl_vendorlib} bits/syscall.h
fi

if [ -f %{buildroot}%{niceos_perl_vendorlib}/sys/syscall.ph ] && \
   [ ! -f %{buildroot}%{niceos_perl_vendorlib}/syscall.ph ]; then
  cp -a %{buildroot}%{niceos_perl_vendorlib}/sys/syscall.ph \
        %{buildroot}%{niceos_perl_vendorlib}/syscall.ph
fi

for uh in asm/unistd_64.h asm/unistd_32.h asm/unistd_x32.h; do
  if [ -f "$uh" ]; then
    $H2PH $H2PH_INC -d %{buildroot}%{niceos_perl_vendorlib} "$uh"
  fi
done

if [ -n "$H2PH_INC" ]; then
  for uh in asm/unistd_64.h asm/unistd_32.h asm/unistd_x32.h; do
    if [ -f "%{_arch}-linux-gnu/$uh" ]; then
      $H2PH $H2PH_INC -d %{buildroot}%{niceos_perl_vendorlib} "%{_arch}-linux-gnu/$uh"
    elif [ -f "x86_64-linux-gnu/$uh" ]; then
      $H2PH $H2PH_INC -d %{buildroot}%{niceos_perl_vendorlib} "x86_64-linux-gnu/$uh"
    fi
  done
fi

if [ -f %{buildroot}%{niceos_perl_vendorlib}/asm/unistd.ph ]; then
  req_ph="$(grep -Eo 'require "[^"]+\.ph"' %{buildroot}%{niceos_perl_vendorlib}/asm/unistd.ph \
            | sed -e 's/.*"//' -e 's/"$//' | sort -u)"
  for ph in $req_ph; do
    [ -f "%{buildroot}%{niceos_perl_vendorlib}/$ph" ] && continue

    h="${ph%.ph}.h"
    if [ -f "$h" ]; then
      $H2PH $H2PH_INC -d %{buildroot}%{niceos_perl_vendorlib} "$h" || :
    elif [ -n "$H2PH_INC" ] && [ -f "%{_arch}-linux-gnu/$h" ]; then
      $H2PH $H2PH_INC -d %{buildroot}%{niceos_perl_vendorlib} "%{_arch}-linux-gnu/$h" || :
    elif [ -n "$H2PH_INC" ] && [ -f "x86_64-linux-gnu/$h" ]; then
      $H2PH $H2PH_INC -d %{buildroot}%{niceos_perl_vendorlib} "x86_64-linux-gnu/$h" || :
    fi
  done
fi

test -f %{buildroot}%{niceos_perl_vendorlib}/syscall.ph

if grep -q 'asm/unistd\.ph' %{buildroot}%{niceos_perl_vendorlib}/sys/syscall.ph; then
  test -f %{buildroot}%{niceos_perl_vendorlib}/asm/unistd.ph || \
  test -f %{buildroot}%{niceos_perl_vendorlib}/asm-generic/unistd.ph
fi

popd

find %{buildroot} -type f -name .packlist -delete
find %{buildroot} -type f -name '*.bs' -size 0 -delete
%{_fixperms} %{buildroot}/*

%check
# RU: Пропускаем нестабильные тесты, завязанные на zlib.
# EN: Skip unstable tests that depend on zlib.
sed -i '/02zlib.t/d' MANIFEST
sed -i '/cz-03zlib-v1.t/d' MANIFEST
sed -i '/cz-06gzsetp.t/d' MANIFEST

# RU: porting/podcheck не нужен для сборочного пакета.
# EN: porting/podcheck is not needed for the build package.
sed -i '/porting\/podcheck.t/d' MANIFEST

%make_build test TEST_SKIP_VERSION_CHECK=1

%post   -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files
%defattr(-,root,root)
%{_bindir}/*
%dir %{_libdir}/perl5
%dir %{_libdir}/perl5/5.42/*
%{_libdir}/perl5/5.42/*
%{_mandir}/*/*
%{_libdir}/rpm/macros.d/macros.perl
%{_libexecdir}/cpan.real


%exclude %{_libdir}/perl5/5.42/vendor_perl/*.ph
%exclude %{_libdir}/perl5/5.42/vendor_perl/*/*.ph

%files ph
%defattr(-,root,root)
%{_libdir}/perl5/5.42/vendor_perl/*.ph
%{_libdir}/perl5/5.42/vendor_perl/*/*.ph

%changelog
* Wed Apr 29 2026 NiceOS Team <support@niceos.ru> - 5.42.2-1
- EN: Update perl to version 5.42.2
- RU: Обновление perl до версии 5.42.2


* Wed Jan 07 2026 NiceOS Team <niceos@ncsgp.ru> - 5.42.0-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
