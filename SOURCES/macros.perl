# Built: ООО "НАЙС СОФТ ГРУПП" 5024245440 <niceos@ncsgp.ru>
# Лицензия: ООО "НАЙС СОФТ ГРУПП" — все права защищены

# Начало файла с макросами для сборки Perl-пакетов в RPM
# Эти макросы специфичны для Perl и зависят от системы фильтрации в ядре RPM.
# Примечание: макросы не приведут к сбою сборки, если фильтрация в RPM отсутствует.

# Макрос для очистки переменных окружения перед сборкой Perl-пакетов
# Очищает переменные, влияющие на Makefile.PL, и задает параметры для автоматизации
# Использование: в секции %build перед вызовом "%{__perl} Makefile.PL ..."
%perl_ext_env_unset %{expand:
unset PERL_MM_OPT MODULEBUILDRC PERL5INC
export PERL_AUTOINSTALL="--defaultdeps"
export PERL_MM_USE_DEFAULT=1
}

# Макросы, специфичные для NiceOS
# Путь к интерпретатору Perl
%__perl         %{_bindir}/perl
# Путь к библиотекам сайта
%perl_sitelib   %(eval "`perl -V:installsitelib`"; echo $installsitelib)
# Путь к архитектурным библиотекам сайта
%perl_sitearch  %(eval "`perl -V:installsitearch`"; echo $installsitearch)

#############################################################################
# Макросы Perl, исключенные из rpm >= 4.15
# Путь к архитектурным библиотекам вендора
%perl_vendorarch %(eval "`%{__perl} -V:installvendorarch`"; echo $installvendorarch)
# Путь к библиотекам вендора
%perl_vendorlib  %(eval "`%{__perl} -V:installvendorlib`"; echo $installvendorlib)
# Путь к архитектурным библиотекам ядра
%perl_archlib    %(eval "`%{__perl} -V:installarchlib`"; echo $installarchlib)
# Путь к приватным библиотекам ядра
%perl_privlib    %(eval "`%{__perl} -V:installprivlib`"; echo $installprivlib)

#############################################################################
# Макросы для фильтрации зависимостей

# Указание версии фильтрации (увеличивать при изменении правил фильтрации)
%perl_default_filter_revision 3

# Фильтрация зависимостей для Perl-пакетов по умолчанию
# Исключает файлы в _docdir из анализа зависимостей и некоторые специфичные Perl-предоставления
# Использование: вызывать как "%{?perl_default_filter}" перед блоком %description
%perl_default_filter %{expand:
%global __provides_exclude_from %{?__provides_exclude_from:%__provides_exclude_from|}^%{_docdir}
%global __requires_exclude_from %{?__requires_exclude_from:%__requires_exclude_from|}^%{_docdir}
%global __provides_exclude %{?__provides_exclude:%__provides_exclude|}^perl\\\\(VMS|^perl\\\\(Win32|^perl\\\\(DB\\\\)|^perl\\\\(UNIVERSAL\\\\)
%global __requires_exclude %{?__requires_exclude:%__requires_exclude|}^perl\\\\(VMS|^perl\\\\(Win32
}

#############################################################################
# Макросы для создания подмодуля "-tests" для тестов
# Примечание: эти макросы экспериментальны, их интерфейс и поведение могут измениться
# Рекомендация: использовать с условиями (например, %{?perl_subpackage_tests})

# Определение версии Perl
%perl_version   %(eval "`%{__perl} -V:version`"; echo $version)
# Путь к директории тестов
%perl_testdir   %{_libexecdir}/perl5-tests
# Имя дистрибутива CPAN из имени пакета
%cpan_dist_name %(eval echo %{name} | %{__sed} -e 's/^perl-//')

# Макрос для добавления зависимостей тестов и основного пакета
%tests_req() %{expand:
BuildRequires: %*
%tests_subpackage_requires %*
}

# Макрос для исправления shebang в тестовых файлах
# Исправляет или добавляет #! к Perl-скриптам для корректной работы и проверки rpmlint
%fix_shbang_line() \
TMPHEAD=`mktemp`\
TMPBODY=`mktemp`\
for file in %* ; do \
    head -1 $file > $TMPHEAD\
    tail -n +2 $file > $TMPBODY\
    %{__perl} -pi -e '$f = /^#!/ ? "" : "#!%{__perl}$/"; $_="$f$_"' $TMPHEAD\
    cat $TMPHEAD $TMPBODY > $file\
done\
%{__perl} -MExtUtils::MakeMaker -e "ExtUtils::MM_Unix->fixin(qw{%*})"\
%{__rm} $TMPHEAD $TMPBODY\
%{nil}

# Дополнительные зависимости для подмодуля -tests
%tests_subpackage_requires() %{expand:
%global __tests_spkg_req %{?__tests_spkg_req} %*
}

# Дополнительные предоставления для подмодуля -tests
%tests_subpackage_provides() %{expand:
%global __tests_spkg_prov %{?__tests_spkg_prov} %*
}

# Макрос, выполняемый перед секцией %check
# Копирует тесты в специальную директорию и подготавливает их
%__perl_check_pre %{expand:
%{?__spec_check_pre}
pushd %{buildsubdir}
%define perl_br_testdir %{buildroot}%{perl_testdir}/%{cpan_dist_name}
%{__mkdir_p} %{perl_br_testdir}
%{__tar} -cf - %{__perl_test_dirs} | ( cd %{perl_br_testdir} && %{__tar} -xf - )
find . -maxdepth 1 -type f -name '*META*' -exec %{__cp} -vp {} %{perl_br_testdir} ';'
find %{perl_br_testdir} -type f -exec %{__chmod} -c -x {} ';'
T_FILES=`find %{perl_br_testdir} -type f -name '*.t'`
%fix_shbang_line $T_FILES
%{__chmod} +x $T_FILES
%{_fixperms} %{perl_br_testdir}
popd
}

# Основной макрос для создания подмодуля -tests
# Использование: %{?perl_subpackage_tests:%perl_subpackage_tests t/ one/ three.sql}
%perl_subpackage_tests() %{expand:
%global __perl_package 1
%global __perl_test_dirs %*
%global __spec_check_pre %{expand:%{__perl_check_pre}}
%package tests
Summary: Тестовый набор для пакета %{name}
Group: Development/Debug
Requires: %{name} = %{?epoch:%{epoch}:}%{version}-%{release}
Requires: /usr/bin/prove
%{?__tests_spkg_req:Requires: %__tests_spkg_req}
%{?__tests_spkg_prov:Provides: %__tests_spkg_prov}
AutoReqProv: 0
%description tests
Этот пакет предоставляет тестовый набор для пакета %{name}.
%files tests
%defattr(-,root,root,-)
%{perl_testdir}
}

# Упрощенный макрос для стандартного расположения тестов в t/
%perl_default_subpackage_tests %perl_subpackage_tests t/
