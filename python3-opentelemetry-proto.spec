#
# Conditional build:
%bcond_without	tests	# unit tests

Summary:	OpenTelemetry Python Proto
Summary(pl.UTF-8):	Protokół OpenTelemetry dla Pythona
Name:		python3-opentelemetry-proto
Version:	1.40.0
Release:	1
License:	Apache v2.0
Group:		Libraries/Python
#Source0Download: https://pypi.org/simple/opentelemetry-proto/
Source0:	https://files.pythonhosted.org/packages/source/o/opentelemetry-proto/opentelemetry_proto-%{version}.tar.gz
# Source0-md5:	ea123fe27e82f86431edf95a913ee588
URL:		https://pypi.org/project/opentelemetry-proto/
BuildRequires:	python3-build
BuildRequires:	python3-hatchling
BuildRequires:	python3-installer
BuildRequires:	python3-modules >= 1:3.9
%if %{with tests}
BuildRequires:	python3-protobuf >= 5.0
BuildRequires:	python3-protobuf < 7
%endif
BuildRequires:	rpm-pythonprov
BuildRequires:	rpmbuild(macros) >= 2.044
Requires:	python3-modules >= 1:3.9
# (not strictly required, but for top dir and to keep versions in sync)
Requires:	python3-opentelemetry-api = 1.40.0
BuildArch:	noarch
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
This library contains the generated code for OpenTelemetry protobuf
data model.

%description -l pl.UTF-8
Ta biblioteka zawiera wygenerowany kod dla modelu danych protobuf.

%prep
%setup -q -n opentelemetry_proto-%{version}

%build
%py3_build_pyproject

%if %{with tests}
# metadata is required for tests
%{__python3} -m zipfile -e build-3/*.whl build-3-test
PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 \
PYTHONPATH=$(pwd)/build-3-test \
%{__python3} -m unittest discover -s tests
%endif

%install
rm -rf $RPM_BUILD_ROOT

%py3_install_pyproject

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc README.rst
%{py3_sitescriptdir}/opentelemetry/proto
%{py3_sitescriptdir}/opentelemetry_proto-%{version}.dist-info
