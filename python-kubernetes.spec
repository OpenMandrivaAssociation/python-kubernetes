Name:		python-kubernetes
Version:	36.0.3
Release:	1
Summary:	Kubernetes python client
License:	Apache-2.0
Group:		Development/Python
URL:		https://github.com/kubernetes-client/python
Source0:	kubernetes-36.0.3.tar.gz
BuildArch:	noarch
BuildSystem:	python
BuildRequires:	python
BuildRequires:	pkgconfig(python)
BuildRequires:	python%{pyver}dist(pip)
BuildRequires:	python%{pyver}dist(setuptools)
BuildRequires:	python%{pyver}dist(wheel)


%description
Kubernetes python client.

%prep
%setup -q -n kubernetes-36.0.3

%files
%license LICENSE
%doc CHANGELOG.md README.md
%{python_sitelib}/kubernetes
%{python_sitelib}/kubernetes-%{version}-py%{pyver}.egg-info
