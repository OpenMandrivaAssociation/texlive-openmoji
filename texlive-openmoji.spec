%global tl_name openmoji
%global tl_revision 79605

Name:		texlive-%{tl_name}
Epoch:		1
Version:	17.0.0
Release:	%{tl_revision}.1
Summary:	Use openmoji through LaTeX commands
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/openmoji
License:	lppl1.3c cc-by-sa-4
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/openmoji.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/openmoji.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This package provides commands like twemojis which allow to use OpenMoji
through LaTeX commands. This relies on images (PDF from SVG), so no
fancy unicode-font stuff is needed and it should work on every
installation.

