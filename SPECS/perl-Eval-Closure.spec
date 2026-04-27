Name:           perl-Eval-Closure
Version:        0.14
Release:        1%{?dist}
Summary:        Evaluate closures in a safe environment
Summary(ru):    Оценка замыканий в безопасной среде
License:        Artistic-1.0-Perl
URL:            https://metacpan.org/pod/Eval::Closure
Source0:        https://cpan.metacpan.org/authors/id/D/DO/DOY/Eval-Closure-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  perl
BuildRequires:  perl(ExtUtils::MakeMaker)

# RU: Зависимости для тестирования.
# EN: Test dependencies.
BuildRequires:  perl(Test::Fatal) >= 0.017
BuildRequires:  perl(Test::Requires) >= 0.11

Requires:       perl

%description
Eval::Closure provides a safer way to generate and execute Perl code references
(closures) dynamically. It helps compile code in a controlled environment and
returns a usable subroutine reference, which is useful for metaprogramming and
dynamic function generation.

%description -l ru
Eval::Closure предоставляет более безопасный способ динамически компилировать и
выполнять Perl-код, создавая замыкания (code references) в контролируемой среде.
Модуль полезен для метапрограммирования и сценариев, где требуется динамическое
создание функций и обработчиков.

%prep
%setup -q -n Eval-Closure-%{version}

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1

%make_build

%check
%{__make} test

%install
%make_install

%perl_process_packlist
%perl_gen_filelist

%{_fixperms} %{buildroot}

%files -f %{name}.files
%doc Changes

%changelog
* Fri Jan 16 2026 NiceOS Team <niceos@ncsgp.ru> - 0.14-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
