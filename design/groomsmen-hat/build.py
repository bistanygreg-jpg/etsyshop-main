# Original groomsmen golf hat birds. python3 build.py -> svg files; node render.js -> transparent PNGs
N='#16243d';W='#fffdf7';O='#f28c28';R='#c8323a';G='#e2b04a';OD='#d4701a'
def svg(vb,b): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}"><g stroke="{N}" stroke-width="17" stroke-linejoin="round" stroke-linecap="round" fill="none">{b}</g></svg>'
def hat(x,y,rot,s=1,band=R):
    return f'''<g transform="translate({x} {y}) rotate({rot}) scale({s})">
<path d="M-82 -8 C-84 -70 -92 -120 -100 -168 C-60 -186 60 -186 100 -168 C92 -120 84 -70 82 -8 Z" fill="{N}"/>
<path d="M-84 -56 C-40 -42 40 -42 84 -56 L82 -14 C40 0 -40 0 -82 -14 Z" fill="{band}" stroke-width="10"/>
<path d="M-140 -20 C-110 14 110 14 140 -20 C152 6 100 34 0 34 C-100 34 -152 6 -140 -20 Z" fill="{N}"/>
<path d="M-62 -150 C-58 -120 -54 -100 -52 -78" stroke="#5a6d8f" stroke-width="13"/></g>'''
def bow(x,y,rot,s=1,c=R):
    return f'''<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M0 0 C-30 -46 -74 -56 -92 -44 C-100 -16 -100 16 -92 44 C-74 56 -30 46 0 0 C30 46 74 56 92 44 C100 16 100 -16 92 -44 C74 -56 30 -46 0 0Z" fill="{c}"/><path d="M-66 -12 L-42 -4 M66 -12 L42 -4" stroke-width="9"/><rect x="-22" y="-26" width="44" height="52" rx="14" fill="{c}"/></g>'''
def ball(x,y,r):
    d=''.join(f'<circle cx="{x+a*r}" cy="{y+b*r}" r="{r*.085:.1f}" fill="#aab3c2" stroke="none"/>' for a,b in[(-.45,-.3),(-.1,-.45),(.27,-.32),(-.27,.02),(.1,-.08),(.45,.02),(-.45,.35),(-.08,.32),(.28,.34),(.08,.62)])
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{W}"/>{d}'
goose=svg('110 0 800 990',f'''
<g stroke-width="17"><path d="M452 752 L440 900" stroke="{N}" stroke-width="48"/><path d="M452 752 L440 900" stroke="{O}" stroke-width="18"/>
<path d="M572 748 L578 900" stroke="{N}" stroke-width="48"/><path d="M572 748 L578 900" stroke="{O}" stroke-width="18"/>
<path d="M418 890 C400 920 380 940 372 962 C410 958 420 968 440 956 C462 968 490 966 520 958 C500 930 480 905 460 890Z" fill="{O}"/>
<path d="M556 890 C540 920 526 940 518 962 C550 958 562 968 582 956 C606 968 634 966 664 958 C644 930 622 905 598 890Z" fill="{O}"/></g>
<path d="M150 520 C172 520 190 512 205 500 C205 520 214 530 232 534 C310 546 380 520 436 494 C520 454 548 420 540 350 C534 290 545 225 610 214 C670 204 724 236 724 292 C724 330 700 352 668 362 C664 420 716 480 716 580 C716 700 620 776 490 776 C330 776 190 690 150 520Z" fill="{W}"/>
<path d="M714 262 C760 262 806 284 842 312 C846 324 838 334 824 334 C780 342 730 346 700 338 C690 312 696 280 714 262Z" fill="{O}"/><path d="M724 308 C760 314 796 318 832 318" stroke-width="10"/>
<circle cx="660" cy="280" r="17" fill="{N}" stroke="none"/><circle cx="666" cy="274" r="6" fill="{W}" stroke="none"/><path d="M632 250 L684 256" stroke-width="12"/>
<path d="M838 470 L846 905" stroke="{N}" stroke-width="36"/><path d="M838 470 L846 905" stroke="#c3cad6" stroke-width="10"/>
<path d="M834 420 L839 560" stroke="{N}" stroke-width="54"/><path d="M834 420 L839 560" stroke="{R}" stroke-width="24"/>
<path d="M826 888 L864 888 C870 930 868 948 862 962 L742 962 C722 956 726 930 750 922 C784 914 812 908 826 888Z" fill="#c3cad6"/>
<path d="M300 580 C400 520 520 520 610 540 C690 556 760 530 806 486 C832 470 866 482 868 508 C870 528 850 532 838 542 C780 610 700 650 610 672 C520 706 430 712 352 690 C366 684 378 676 384 666 C346 660 318 646 300 628 C316 626 328 620 336 612 C320 604 306 594 300 580Z" fill="{W}"/>
<path d="M440 640 C500 640 550 630 600 612 M470 588 C520 588 560 586 600 580" stroke="#9aa6ba" stroke-width="11"/>
{bow(622,410,-6,.86)}{hat(612,216,-9,.92)}''')
P='#f58ba0';PD='#dd5f7d'
fl=svg('110 -30 780 1040',f'''
{ball(500,922,68)}
<path d="M500 640 L500 846" stroke="{N}" stroke-width="44"/><path d="M500 640 L500 846" stroke="{PD}" stroke-width="16"/>
<path d="M452 852 C466 836 480 832 500 832 C526 832 552 838 574 856 C548 866 476 866 452 852Z" fill="{PD}"/>
<path d="M420 640 L340 762 L470 776" stroke="{N}" stroke-width="44"/><path d="M420 640 L340 762 L470 776" stroke="{PD}" stroke-width="16"/>
<path d="M150 560 C176 556 196 548 214 530 C290 440 420 400 520 440 C570 460 600 440 600 400 C600 350 520 330 500 262 C482 190 540 130 610 134 C680 138 724 190 712 250 C706 276 690 288 668 290 C640 290 632 262 612 250 C592 244 584 262 594 282 C616 330 690 350 690 440 C690 590 560 692 410 684 C330 680 270 650 236 610 C210 616 170 600 150 560Z" fill="{P}"/>
<path d="M694 190 C748 184 796 214 800 262 C804 310 780 342 756 350 C746 316 730 290 690 284 C672 254 674 214 694 190Z" fill="{W}"/><path d="M800 262 C804 310 780 342 756 350 C750 326 742 308 728 298 C750 292 776 280 800 262Z" fill="{N}"/>
<circle cx="640" cy="206" r="16" fill="{N}" stroke="none"/><circle cx="646" cy="200" r="6" fill="{W}" stroke="none"/><path d="M612 176 L664 180" stroke-width="12"/>
<path d="M236 566 C310 480 420 460 520 500 C500 590 410 640 300 624 C316 618 326 610 330 602 C292 602 262 590 236 566Z" fill="{PD}"/><path d="M352 560 C400 556 440 544 474 524" stroke-width="11"/>
{bow(655,420,30,.74,N).replace('stroke-width="9"','stroke="#5a6d8f" stroke-width="9"')}
{hat(602,146,-10,.74,G)}''')
GR='#1f6b4a';TX='#3f66a6'
duck=svg('90 60 840 930',f'''
<path d="M420 780 L410 900" stroke="{N}" stroke-width="48"/><path d="M420 780 L410 900" stroke="{O}" stroke-width="18"/><path d="M545 780 L552 900" stroke="{N}" stroke-width="48"/><path d="M545 780 L552 900" stroke="{O}" stroke-width="18"/>
<path d="M388 890 C370 920 350 940 342 962 C380 958 390 968 410 956 C432 968 460 966 490 958 C470 930 450 905 430 890Z" fill="{O}"/>
<path d="M530 890 C514 920 500 940 492 962 C524 958 536 968 556 956 C580 968 608 966 638 958 C618 930 596 905 572 890Z" fill="{O}"/>
<path d="M130 520 C160 540 196 536 214 506 C222 482 206 466 190 474" stroke-width="17"/>
<path d="M130 540 C220 590 330 530 420 480 C500 440 600 430 660 480 C710 530 716 640 670 710 C620 780 530 800 440 796 C290 790 160 700 130 540Z" fill="{TX}"/>
<path d="M548 462 L684 474 C716 530 720 620 684 696 C628 640 572 560 548 462Z" fill="{W}"/><circle cx="676" cy="566" r="11" fill="{N}" stroke="none"/>
<path d="M516 452 C520 420 524 400 510 370 C480 300 490 200 580 170 C670 144 746 200 744 284 C742 340 700 370 672 384 C664 410 670 440 680 462 C630 490 560 484 516 452Z" fill="{GR}"/>
<path d="M512 432 C560 466 630 468 678 440 L686 476 C634 510 556 504 504 470Z" fill="{W}"/>
<path d="M738 236 C780 250 830 262 868 262 C886 268 884 290 866 296 C820 318 760 324 722 318 C712 290 718 256 738 236Z" fill="{G}"/><path d="M742 286 C780 290 820 288 858 280" stroke-width="10"/>
<circle cx="662" cy="246" r="26" fill="{W}" stroke="none"/><circle cx="668" cy="248" r="16" fill="{N}" stroke="none"/><path d="M630 208 L694 214" stroke-width="13"/>
<path d="M544 236 C552 214 566 202 584 196" stroke="#6db892" stroke-width="13"/>
{bow(612,506,5,.8)}
{ball(818,462,44)}
<path d="M744 470 C746 540 786 566 818 566 C850 566 890 540 892 470Z" fill="{G}"/><path d="M818 566 L818 690" stroke-width="40"/><path d="M768 700 L868 700" stroke-width="46"/><path d="M818 566 L818 696 M772 700 L864 700" stroke="{G}" stroke-width="13"/>
<path d="M250 590 C340 530 450 540 530 580 C610 620 700 620 780 590 C810 580 838 590 836 616 C834 634 820 640 800 646 C740 690 640 720 540 716 C450 730 360 716 296 680 C312 678 324 670 330 662 C296 648 266 624 250 590Z" fill="{TX}"/><path d="M764 594 C754 616 758 640 770 660" stroke="{W}" stroke-width="14"/>
<path d="M400 640 C450 650 500 650 550 644" stroke="{N}" stroke-width="12"/>
''')
for n,s in dict(goose=goose,flamingo=fl,duck=duck).items(): open(n+'.svg','w').write(s)
