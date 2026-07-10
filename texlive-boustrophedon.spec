%global tl_name boustrophedon
%global tl_revision 79090

Name:		texlive-%{tl_name}
Epoch:		1
Version:	1.1.0
Release:	%{tl_revision}.1
Summary:	A LaTeX package for boustrophedon typography
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/boustrophedon
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/boustrophedon.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/boustrophedon.doc.r%{tl_revision}.tar.xz
Source2:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/boustrophedon.source.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
BuildRequires:	texlive-tlpkg
%texlive_base_requires
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This package typesets text in boustrophedon style, alternating the
writing direction on each line. Have you ever wondered why most Western
languages are written left-to-right, while many Middle Eastern languages
are written right-to-left? Both conventions may seem arbitrary today --
but this was not always the case. In one of the earliest fully developed
alphabets, the Archaic Greek alphabet (from alpha and beta, hence
"alphabet"), writing was often performed boustrophedon, meaning "as the
ox turns in ploughing." Text was written left-to-right on one line, then
right-to-left on the next, with both the direction of the text and the
letterforms themselves mirrored accordingly. This method creates a
continuous flow of reading, as the reader does not need to jump back to
the start of each new line, but instead follows the text in a natural
back-and-forth motion. Reading takes some getting used to, but after a
while it becomes surprisingly natural.

