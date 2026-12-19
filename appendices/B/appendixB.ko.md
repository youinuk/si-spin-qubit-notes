---
title: "기호·기저·단위 대조표"
lang: ko-KR
footer: "실리콘 양자점과 스핀 큐비트  /  부록 B"
---

# 부록 B. 기호·기저·단위 대조표

논문이나 시뮬레이션 코드를 비교할 때는 **기저 순서, 행렬원소의 위치, 부호 규약, 단위**를 먼저 맞추어야 한다. 아래 표는 1–5장, 7–14장과 부록 A에서 사용하는 규약을 한곳에 모은 참조표다. 마지막 절에서는 같은 물리 상태를 세 기저에 옮겨 적고 4준위 부분 추적을 검산해, 기저 변환이 준위 간격과 측정 확률을 보존함을 확인한다.

## B.1 좌표와 기저 {#sec-b-bases}

| 기호 | 이 교재에서의 뜻 | 주로 쓰는 곳 |
|-----------------|----------------------------------------------------------|-----------------|
| $\mathbf r=(x,y,z)$ | 실험실 또는 결정에 고정한 공간 좌표. 예제에서는 $z$를 양자우물 성장축 `[001]`로 둔다. | 7장, 11장 |
| $X,\ X(t)$ | 양자점 중심의 위치, 또는 경로를 따라 움직이는 중심 좌표. $v=\dot X$는 부호를 포함한 경로 방향 속도다. | 7–14장 |
| $\xi = x - X$ | 양자점 중심 $X$로부터 전자의 상대 수평 좌표. | 11장 |
| $\lvert+z\rangle,\lvert-z\rangle$ | 성장축 방향 $\pm k_0$ 부근의 고정 bare-valley 기저의 밸리 표지. | 7–10장, 14장 |
| $\lvert e(X)\rangle,\lvert g(X)\rangle$ | 주어진 $X$에서 밸리 블록을 대각화해 얻는 들뜬·바닥 상태. 열 순서는 $(e,g)$다. | 9장, 11–14장 |
| $\lvert\uparrow\rangle,\lvert\downarrow\rangle$ | 지정한 양자화 축의 스핀 상태. $g>0$ 실리콘에서 $\uparrow$가 높은 에너지($+E_Z/2$), $\downarrow$가 바닥($-E_Z/2$)이다. | 1–5장, 11–14장 |
| $\lvert 0\rangle,\lvert 1\rangle$ | 1부 회로·게이트의 논리 큐비트 이름. 바닥 상태를 $\lvert 0\rangle\equiv\lvert\downarrow\rangle$, 들뜬 상태를 $\lvert 1\rangle\equiv\lvert\uparrow\rangle$로 대응시킨다. | 1–5장 |
| $\mathcal P,\ \mathcal Q$ | 저에너지 4준위 투영 부분공간($\dim\mathcal P=4$)과 그 직교 여공간. 각각의 사영 연산자는 $P,Q$이고 $P+Q=I$다. | 11장 |

**스핀 축과 성장축.** 밸리 켓 안의 $\pm z$는 결정에 붙은 이름이다. 스핀의 국소 양자화 축은 제만 항이 정한다. 스칼라 $g$를 쓰는 모형에서 $\mathbf B(X)$의 방향이 위치에 따라 기울면 국소 스핀 축도 함께 변할 수 있다. 14장의 예제는 방향이 일정한 스핀 축을 사용하므로 이동 기저 변환이 밸리에만 작용한다.

**스핀 에너지 부호와 논리 기저 대응.** 전자는 음전하($-e$)를 띠므로 스핀 자기 모멘트 $\boldsymbol\mu_s$가 스핀 각운동량과 반대 방향이며, 국소 자기장 $\mathbf B$ 방향을 $+z$ 양자화 축으로 잡으면 제만 해밀토니안은 $H_Z = -\boldsymbol\mu_s\cdot\mathbf B = +\frac{1}{2}g\mu_B B_0\,\sigma_z = +\frac{E_Z}{2}\,\sigma_z$다. 실리콘 전자($g\simeq +2>0$)에서는 $\lvert\downarrow\rangle$($\sigma_z=-1$)이 바닥 상태, $\lvert\uparrow\rangle$($\sigma_z=+1$)이 들뜬 상태다(반면 $g\simeq -0.44<0$인 GaAs 문헌에서는 에너지 순서가 반대다). 이 책 전체에서는 행렬과 파울리 연산자($\sigma_i$)의 순서를 물리적 스핀 고유기저 $(\lvert\uparrow\rangle,\lvert\downarrow\rangle)$로 고정해 $H_Z=+(E_Z/2)\sigma_z$와 블로흐 방정식 $\dot{\mathbf r}=\boldsymbol\omega_L\times\mathbf r$($\boldsymbol\omega_L=\frac{g\mu_B}{\hbar}\mathbf B$)을 유지하되, 1부 회로·게이트에서는 바닥 상태를 $\lvert 0\rangle\equiv\lvert\downarrow\rangle$, 들뜬 상태를 $\lvert 1\rangle\equiv\lvert\uparrow\rangle$로 적는다. 파울리 행렬 기호는 스핀 $\sigma_i$, 좌·우 전하 $\tau_i^{\mathrm{ch}}$, 단일항 전하 블록 $\tau_i^{\mathrm S}$, 밸리 $\tau_i$로 구별한다.

| 규약 구분 | 행렬 기저 순서 | 제만 해밀토니안 ($g>0$ Si) | 논리 기저 대응 | 문헌 비교 주의 |
|:---|:---|:---|:---|:---|
| **이 책의 표준 규약** | $(\lvert\uparrow\rangle,\lvert\downarrow\rangle)$ | $H_Z=+\frac{E_Z}{2}\sigma_z$ ($\lvert\downarrow\rangle$ 바닥) | $\lvert 0\rangle=\lvert\downarrow\rangle,\;\lvert 1\rangle=\lvert\uparrow\rangle$ | $U_{ZZ}(\pi)$의 CZ 보정은 $R_z(+\pi/2)$ |
| **바닥 우선 행렬 관례** | $(\lvert 0\rangle,\lvert 1\rangle)=(\lvert\downarrow\rangle,\lvert\uparrow\rangle)$ | $H_Z=-\frac{E_Z}{2}Z$ | $\lvert 0\rangle=(1,0)^{\mathsf T}$ | $Z$ 회전 및 CZ 보정 부호가 반전 |
| **GaAs 문헌 ($g<0$)** | $(\lvert\uparrow\rangle,\lvert\downarrow\rangle)$ | $g<0$이므로 $\lvert\uparrow\rangle$이 바닥 | 문헌별 별도 확인 | Si와 바닥·들뜬 스핀 이름이 반대 |


**네 성분의 순서.** 스핀을 바깥 인덱스, 밸리를 안쪽 인덱스로 둔다(텐서곱 $\text{스핀}\otimes\text{밸리}$). NumPy에서 배열 인덱스는 0부터 센다. 밸리를 바깥 인덱스로 바꾸려면 아래 각 열에서 기존 인덱스 순서를 $(0,2,1,3)$으로 재배열한다.

| 인덱스 | 고정 밸리 곱기저 ($\mathcal B_{\mathrm{fixed}}$) | 순간 밸리 곱기저 |
|:------:|:------------------------------------------------|:-------------------------------|
| 0 | $\lvert\uparrow,+z\rangle$ | $\lvert\uparrow,e\rangle$ |
| 1 | $\lvert\uparrow,-z\rangle$ | $\lvert\uparrow,g\rangle$ ($=A$) |
| 2 | $\lvert\downarrow,+z\rangle$ | $\lvert\downarrow,e\rangle$ ($=B$) |
| 3 | $\lvert\downarrow,-z\rangle$ | $\lvert\downarrow,g\rangle$ |

같은 위치의 두 밸리 고유벡터를 고정 기저 성분으로 써서 $U_v=(\lvert e\rangle,\lvert g\rangle)$의 열에 놓는다. 스핀 축을 유지하면 $U=I_s\otimes U_v$로 놓고 고정 기저 성분 $\Psi$와 순간 기저 성분 $\mathbf c$를 $\Psi=U\mathbf c$, $\mathbf c=U^\dagger\Psi$로 변환한다. $U(t)$가 시간에 따라 변할 때 이동 기저에서 적분하는 생성자는 $U^\dagger H U-i\hbar U^\dagger\dot U$다. 고정 기저에서는 $H$만으로 적분한다(**기저 변환항을 고정 기저에 중복해 더하지 않는다**). 두 식이 같은 진화를 기술하므로 최종 확률을 비교할 때는 사영 연산자의 기저도 맞춘다(9.4절, 14.3절).

\clearpage

## B.2 행렬원소, 준위 간격, 그리고 문헌 간 규약 대조 {#sec-b-energies}

| 기호 | 정의 또는 읽는 법 |
|-------------------------------|----------------------------------------------------------------------------------|
| $\Delta_{\mathrm{int}}$ | 고정 순서 $(+z,-z)$에서 $\langle+z\mid H_v\mid-z\rangle$. 윗줄 오른쪽의 복소 결합이다. |
| $\phi_v$ | $\arg\Delta_{\mathrm{int}}$. 이 규약에서 바닥 상태 $\lvert g\rangle$의 $-z$ 성분은 $+z$ 성분에 대해 $\pi-\phi_v$의 상대위상을 갖는다. |
| $\mathbf h_v$ | 밸리 유효 장 $(\operatorname{Re}\Delta_{\mathrm{int}},\, -\operatorname{Im}\Delta_{\mathrm{int}},\, 0)$. 블로흐 적도 방위각은 $-\phi_v$, 바닥 상태 $\lvert g\rangle$는 반대 방향($\pi-\phi_v$)이다(8.5절). |
| $\sigma_\Delta,\ a_x, a_y$ | 합금 무질서 모형에서 복소 결합 성분 $\Delta_R, \Delta_I$의 분산 매개변수($\operatorname{Var}=\sigma_\Delta^2/2$)와 공간 상관 길이(8.2절). 13.5절에서는 같은 $a_x,a_y$를 구속 포락선 폭의 기호로 쓴다. |
| $E_{\mathrm{VS}}$ | 이 교재의 밸리 블록에서 $2\lvert\Delta_{\mathrm{int}}\rvert$. 두 대각 원소가 공통 이동만 갖는 경우다. |
| $\eta,\ \eta_v$ | 국소 단열성 척도. 스핀 축 변화는 $\eta=\lvert\dot{\hat{\mathbf n}}\rvert/(2\omega_L)$ (4.2절), 밸리 위상 변화는 $\eta_v=\hbar\lvert\dot\phi_v\rvert/(2E_{\mathrm{VS}})$ (9.4절). |
| $\Delta_*,\ \dot\Delta_*,\ \alpha$ | 복소 궤적의 최소 간격 순간 $t_*$에서 평가한 결합과 변화율(아래첨자 $*$, 켤레는 위첨자 $*$). 스윕률 $\alpha=\dot\delta_{\mathrm{eff}}$. 밸리만 있는 10장의 복소 궤적을 국소 선형화하면 $\lvert\alpha\rvert=2\lvert\dot\Delta_*\rvert$ (10.3절). |
| $E_Z$ | 양의 제만 간격. 11–14장의 곱기저에서는 스핀 에너지 $\pm E_Z/2$를 사용한다. 스칼라 $g$ 모형에서 $E_Z=\lvert g\rvert\mu_B\lvert\mathbf B\rvert$. |
| $\delta,\ \delta_{\mathrm{eff}}$ | $\delta=E_Z-E_{\mathrm{VS}}$는 결합 전 두 간격의 차다. 대각 보정이 추가되면 실제 축소 블록의 두 대각 원소 차이를 $\delta_{\mathrm{eff}}$로 읽는다. |
| $b_\perp,\ b_\parallel$ | 같은 이동 방향으로 미분한 자기장 성분의 기울기. 국소 스핀 축에 수직인 성분은 합성 SOC·EDSR, 평행인 성분은 제만 간격 요동에 기여한다([13.5절](../../chapters/13/chapter13.ko.md#sec-charge-noise)의 에너지 기울기 $\partial_X E_Z$ 참조). 에너지 기울기와는 단위가 다르다. |
| $\langle g\mid\xi\mid e\rangle$ | 계면·궤도 혼합이 만드는 밸리 간 위치 행렬원소(길이 단위; $-e$를 곱하면 밸리 간 쌍극자 모멘트, 11.3절). |
| $M,\ 2\lvert M\rvert$ | $M=\langle A\mid H_{\mathrm{sv}}^{\mathrm{proj}}\mid B\rangle$, $A=\lvert\uparrow,g\rangle$, $B=\lvert\downarrow,e\rangle$. $\delta_{\mathrm{eff}}=0$에서 공명쌍의 간격은 $2\lvert M\rvert$다. |
| $\kappa$ | 11.5절·14장의 $\sigma_z\otimes\tau_z^{\mathrm{eig}}$ 계수. 같은 밸리 안의 제만 간격에 $\pm2\kappa$를 더한다($A,B$는 둘 다 $-\kappa$ 이동). |
| $J$ (교환) / $J,\ Jv,\ w^\mathsf T J,\ \mathcal L(A,D)$ | 2–3장·5장에서는 두 전자 단일항–삼중항 교환 간격 $J=E_T-E_S$ ($H_J=\frac{J}{4}\boldsymbol\sigma_1\cdot\boldsymbol\sigma_2$, 3.3절). 부록 A에서는 야코비안 $J$, JVP, VJP, 행렬 지수의 프레셰 도함수 $\int_0^1 e^{(1-s)A}De^{sA}\,ds$. |

고정 bare-valley 기저에서 $H_v=\operatorname{Re}\Delta_{\mathrm{int}}\,\tau_x-\operatorname{Im}\Delta_{\mathrm{int}}\,\tau_y$다. $\tau_y$의 윗줄 오른쪽 원소가 $-i$이므로 허수부 앞의 마이너스가 $\Delta_{\mathrm{int}}$를 복원한다. 이 기저에서는 $\tau_z$가 $+z$와 $-z$를 구별한다. 순간 기저에서는 $\tau_z^{\mathrm{eig}}=\lvert e\rangle\langle e\rvert-\lvert g\rangle\langle g\rvert$가 들뜬 상태와 바닥 상태를 구별하며, 두 연산자는 같은 기저에서 일반적으로 서로 다른 행렬이다.

**공명 블록과 위상 변환.** 공통 대각 에너지를 뺀 공명 블록과 고유에너지 차이는 다음과 같다.

$$
H_{\mathrm{res}}=
\begin{pmatrix}
\delta_{\mathrm{eff}}/2 & M\\
M^*&-\delta_{\mathrm{eff}}/2
\end{pmatrix},
\qquad
G=\sqrt{\delta_{\mathrm{eff}}^2+4|M|^2}.
$$

공명에서 분광으로 읽은 간격이 $0.60\,\mu\mathrm{eV}$이면 비대각 원소 크기는 $|M|=0.30\,\mu\mathrm{eV}$다. $A,B$의 순서를 뒤집으면 $\delta_{\mathrm{eff}}$의 부호가 뒤집히고 윗줄 오른쪽에 $M^*$가 온다. 기저 순서는 유지하고 켓의 위상만 $|A\rangle\mapsto e^{i\chi_A}|A\rangle$, $|B\rangle\mapsto e^{i\chi_B}|B\rangle$로 바꾸면 같은 결합은 $M\mapsto e^{i(\chi_B-\chi_A)}M$으로 적힌다. 두 변환 모두 $G$를 보존한다.

\Needspace{68mm}

### 문헌과 코드의 표기를 맞추는 법

| 항목 | 이 교재의 규약 | 다른 문헌·라이브러리에서 흔한 규약 | 옮겨 적을 때 확인 |
|---------------------|-----------------------------------------|-------------------------------------------|----------------------------------|
| 밸리 파울리 전개 | $\operatorname{Re}\Delta_{\mathrm{int}}\tau_x - \operatorname{Im}\Delta_{\mathrm{int}}\tau_y$ | $\Delta_x\tau_x + \Delta_y\tau_y$ (Künne 등, 식 5 [1]) | 상단 우측 원소가 $\Delta_x - i\Delta_y$ (같은 기저와 파울리 행렬 규약에서 $\Delta_y=-\operatorname{Im}\Delta_{\mathrm{int}}$) |
| 회피 교차 간격 | 비대각 원소 $M$, 공명 간격 $2\lvert M\rvert$ | $\Delta_{\mathrm{gap}}$을 공명 간격으로 정의하면 비대각 원소의 크기는 $\Delta_{\mathrm{gap}}/2$다. Volmer 등의 $\Delta_{\mathrm{sv}}$는 $\lvert M\rvert$에 대응한다(식 4 [2]). | 지수 분자의 $2\pi\lvert M\rvert^2=\pi\Delta_{\mathrm{gap}}^2/2$를 확인한다. |
| LZ 유지 확률 기호 | 10장 $P_{\mathrm{nonad}}$, 12장 $p$, 부록 B $P_{\mathrm D}$ | $P_{\mathrm{LZ}}$가 유지인지 전이인지 논문마다 다름 | $M=0$ 극한에서 $1$인지 $0$인지 반드시 대입 확인 |
| `eigh` 고유벡터 순서 | 열 순서 $(e,g)$ (내림차순) | NumPy/SciPy `eigh`는 오름차순 $(g,e)$ | 마지막 열(`U[:, -1]`)이 $\lvert e\rangle$임을 확인 |
| 4준위 텐서곱 순서 | 스핀 바깥 $\otimes$ 밸리 안쪽 | 밸리 바깥 $\otimes$ 스핀 안쪽, 또는 에너지 오름차순 | 인덱스 순열 $(0,2,1,3)$ 적용 및 상태와 모든 연산자에 같은 순열 적용 |

## B.3 단위, 상수, 그리고 Si/SiGe 상용 척도 {#sec-b-units}

| 항목 | 자주 쓰는 환산 (CODATA 2022 [3]) |
|-------------------------|--------------------------------------------------------------------------------|
| 플랑크 상수 | $h\simeq 4.135667697\,\mu\mathrm{eV}\cdot\mathrm{ns}$, $\hbar=h/(2\pi)\simeq 0.6582119570\,\mu\mathrm{eV}\cdot\mathrm{ns}$ (14장·부록 A 코드 상수 `0.6582119569`) |
| 보어 마그네톤 | $\mu_B\simeq 57.883818\,\mu\mathrm{eV/T}$ |
| 에너지 간격과 진동수 | $E=hf$. $1\,\mu\mathrm{eV}\simeq 241.799\,\mathrm{MHz}$. |
| 각주파수 | $\omega=2\pi f=E/\hbar$. $1\,\mu\mathrm{eV}\simeq 1.51927\,\mathrm{rad/ns}$. |
| 주파수와 시간 | $1\,\mathrm{GHz}=1\,\mathrm{ns}^{-1}$, $1\,\mathrm{MHz}=10^{-3}\,\mathrm{ns}^{-1}$ |
| 속도 | $1\,\mathrm{nm/ns}=1\,\mathrm{m/s}$ |
| 에너지 변화율 | $1\,\mu\mathrm{eV/ns}=10^3\,\mu\mathrm{eV}/\mu\mathrm{s}$. 1차원 경로에서 $\dot\delta=(\partial_X\delta)\dot X$. |

$h$를 쓰면 주기 수가, $\hbar$를 쓰면 라디안 단위 각도가 나온다.

\Needspace{88mm}

### Si/SiGe 양자점의 자주 쓰는 물리 척도

| 물리량 | 대표값·환산 | 본문 참조 |
|---------------------------|-------------------------------------------------------------|-----------|
| 실리콘 격자 상수·원자층 계단 | $a_0\simeq 0.5431\,\mathrm{nm}$, 단일 원자층 높이 $h_{\mathrm{step}}=a_0/4\simeq 0.1358\,\mathrm{nm}$ | 7.2·7.4절 |
| 밸리 파수·계단 위상차 | $k_0\approx 0.85(2\pi/a_0)$ ($2\pi/k_0\approx 0.64\,\mathrm{nm}$), $\lvert\Delta\phi_{\mathrm{step}}\rvert = 2k_0 h_{\mathrm{step}}\simeq 0.85\pi\simeq 153^\circ$ | 7.2·7.4절 |
| 실리콘 전도대 유효질량 | 종방향 $m_l^*\approx 0.92\,m_0$, 횡방향 $m_t^*\approx 0.19\,m_0$ | 7.1·8.1절 |
| 실리콘 제만 환산 ($g\approx 2$) | $B=1\,\mathrm{T}\implies E_Z\simeq 115.77\,\mu\mathrm{eV}$ ($f_L\simeq 27.99\,\mathrm{GHz}$); $0.1\,\mathrm{T}\implies 11.58\,\mu\mathrm{eV}$ | 12.6절 |
| 자기장 기울기 환산 ($g\approx 2$) | $b=1\,\mathrm{mT/nm}\implies \frac{g\mu_B}{2}b\simeq 57.88\,\mathrm{neV/nm}$, $g\mu_B b\simeq 115.77\,\mathrm{neV/nm}$ | 11.3절, 13.5절 |

**검산 1 · 같은 위상을 두 방법으로 계산하기.** 에너지 간격 $1\,\mu\mathrm{eV}$를 $1\,\mathrm{ns}$ 동안 유지하면 주기 수는 $0.241799$다. 여기에 $2\pi$를 곱한 $1.51927\,\mathrm{rad}$가 $Et/\hbar$와 같다. 복소 지수 $e^{-iEt/\hbar}$에는 이 각도를 넣는다.

**검산 2 · Landau–Zener 지수가 무차원인지 확인하기.** 단일 선형 교차에서 $M$이 일정하고 $\delta_{\mathrm{eff}}$가 기울기 $\alpha=\dot\delta_{\mathrm{eff}}$로 변할 때, 무한 시간 Landau–Zener 공식의 비결합 기저 유지 확률(10장의 $P_{\mathrm{nonad}}$, 12장의 $p$와 같은 양)은 다음과 같다.

$$
P_{\mathrm D}=\exp\!\left[-\frac{2\pi |M|^2}{\hbar|\alpha|}\right].
$$

예를 들어 $\partial_X\delta_{\mathrm{eff}}=3\,\mu\mathrm{eV/nm}$, $v=1\,\mathrm{m/s}$이면 $\alpha=3\,\mu\mathrm{eV/ns}$다. $\hbar|\alpha|$와 $|M|^2$의 단위는 모두 $(\mu\mathrm{eV})^2$다. $|M|=0.30\,\mu\mathrm{eV}$라면 $P_{\mathrm D}\simeq 0.751$로, 반대 비결합 상태에 도달할 확률은 약 $0.249$다. 시작과 끝이 교차에 가깝거나 두 번 통과하는 경우에는 10·12장의 유한 구간 계산과 간섭을 따로 확인한다.

\clearpage

## B.4 관측량과 한영 용어 대조표 {#sec-b-observables}

\begingroup
\setlength{\LTpre}{3pt}
\setlength{\LTpost}{3pt}

도착 밀도행렬을 $\rho_f$라 하고 $\Pi_e=|e_f\rangle\langle e_f|$, $\Pi_\downarrow=|\downarrow_f\rangle\langle\downarrow_f|$를 도착점 기저에서 정의한다. 상태와 사영 연산자는 같은 기저로 적는다.

바닥 궤도만 남겨 유효 모형을 만드는 계산은 **부분공간 투영**이라 부른다. 도착 상태에서 특정 결과를 골라 확률을 계산할 때는 **사영 연산자**를 쓴다. 두 문맥 모두 선형대수의 사영을 사용한다.

| 본문 기호와 용어 | 영어 표기 | 계산 또는 판독 기준 |
|---------------------------|----------------------------------------|-------------------------------------------------------|
| $P_e$, 밸리 여기 확률 | valley excitation probability | $\operatorname{Tr}[\rho_f(I_s\otimes\Pi_e)]$. 순간 곱기저 인덱스 0과 2의 합. |
| $P_\downarrow$, 아래 스핀 점유율 | spin-down population | $\operatorname{Tr}[\rho_f(\Pi_\downarrow\otimes I_v)]$. $\uparrow$ 출발·동일 축 판독 시 스핀 반전 확률. |
| $P_{\downarrow,e}$, 동시 점유율 | joint spin-down and valley-excited population | $\operatorname{Tr}[\rho_f(\Pi_\downarrow\otimes\Pi_e)]$. 순간 곱기저 인덱스 2. |
| $C_{xy}$, 가로 스핀 결맞음 | transverse spin coherence | $\rho_s=\operatorname{Tr}_v\rho_f$에서 $2\lvert(\rho_s)_{\downarrow\uparrow}\rvert$. |
| $F$, 상태 충실도 | state fidelity | 순수 목표 상태 $\psi$에 대해 $\langle\psi\mid\rho_s\mid\psi\rangle$. |
| $F_{\mathrm{avg}},\ F_{\mathrm{cal}},\ F_{\mathrm{proc}}$ | average gate / calibrated / process fidelity | 6개 블로흐 축 평균(보정 전·후), 동일 목표의 큐비트 CPTP 채널에서는 $F_{\mathrm{avg}}=(2F_{\mathrm{proc}}+1)/3$ (13.3·14.4절). |
| $P_S,\ P_{\mathrm{read}}$ | singlet return / sensor classification probability | 이상적 단일항 귀환 확률과 센서의 단일항 판정 비율. 두 판정 확률이 일정하면 $P_{\mathrm{read}}=b+(a-b)P_S$ (13.4절). |
| $T_1,\ T_{1,v},\ T_2^*$ | spin relaxation / valley relaxation / inhomogeneous dephasing time | 스핀 평형 이완, 들뜬 밸리 수명, 준정적 잡음의 가우스 결맞음 시간(11·13장). |

순수 상태의 순간 곱기저 성분이 $\mathbf c=(c_0,c_1,c_2,c_3)^{\mathsf T}$라면 $P_e=|c_0|^2+|c_2|^2$이고 $P_{\downarrow,e}=|c_2|^2$다. 잡음을 넣어 얻은 여러 시행의 앙상블 결맞음은 $\rho_s$를 먼저 평균한 뒤 가로 성분의 절댓값을 취한다(14.5절). 스핀과 밸리가 함께 바뀌는 공명 전이를 가리킬 때는 **스핀–밸리 플립플롭**(spin–valley flip-flop)이라 쓴다.

### 주요 물리·수치 용어 한영 대조 (영문판 대응)

| 한국어 표준 용어 | 영어 표기 |
|----------------------------------------|---------------------------------------------------|
| 밸리 준위 간격 | valley splitting |
| 고정 bare-valley 기저 / 순간 밸리 고유기저 | fixed bare-valley basis / instantaneous valley eigenbasis |
| 합금 무질서 / 공간 상관 | alloy disorder / spatial correlation |
| 회피 교차 / 최소 간격 / 측면 교차([12.1절](../../chapters/12/chapter12.ko.md#sec-resonance-locations)) | avoided crossing / minimum gap / flank crossing |
| 단열 추종 / 비결합 상태 유지 | adiabatic following / diabatic survival |
| 고유 스핀–궤도 결합 / 합성 스핀–궤도 결합 | intrinsic spin–orbit coupling / synthetic spin–orbit coupling |
| 밸리 간 쌍극자 모멘트 / 스핀 이완 핫스폿 | intervalley dipole moment / spin-relaxation hot spot |
| 부분 추적 / 파울리 스핀 봉쇄 / 판독 대비 | partial trace / Pauli spin blockade (PSB) / readout contrast |
| 가상 $Z$ 보정 / 공통 난수 | virtual-$Z$ correction / common random numbers (CRN) |
| 자동 미분 / 야코비안 / 프레셰 도함수 | automatic differentiation (AD) / Jacobian / Fréchet derivative |

\endgroup

\clearpage

## B.5 기저 검산 · 기저 변환과 부분 추적 불변성 {#sec-b-worked}

### 검산 1 · 같은 2준위 밸리 상태를 세 기저에 쓰기

고정 순서 $(+z,-z)$에서 $\Delta_{\mathrm{int}}=(3+4i)\,\mu\mathrm{eV}$이고, 정규화한 입력 성분을 $\psi=(1,i)^{\mathsf T}/\sqrt2$로 두자. 이 상태의 들뜬 밸리 확률을 세 가지 표현으로 계산한다.

1. **고정 순서 $(+z,-z)$.** 윗줄 오른쪽에 $\Delta_{\mathrm{int}}$를 넣는다. 고유에너지는 $\pm5\,\mu\mathrm{eV}$이므로 준위 간격은 $10\,\mu\mathrm{eV}$다. $e^{-i\phi_v}=\Delta_{\mathrm{int}}^*/|\Delta_{\mathrm{int}}|=0.6-0.8i$를 대입하면
$$
H_v=\begin{pmatrix}0&3+4i\\3-4i&0\end{pmatrix}\mu\mathrm{eV},
\qquad
|e\rangle=\frac{1}{\sqrt2}\begin{pmatrix}1\\0.6-0.8i\end{pmatrix},
\qquad
\langle e\mid\psi\rangle=0.1+0.3i .
$$
   따라서 $P_e=0.10$이다. 이 수치는 $\langle\psi|\Pi_e|\psi\rangle$에 $\Pi_e=|e\rangle\langle e|$를 넣어도 얻어진다.
2. **순간 고유기저 $(e,g)$.** $U_v=(|e\rangle,|g\rangle)$로 변환하면 $H_v'=U_v^\dagger H_v U_v=\operatorname{diag}(5,-5)\,\mu\mathrm{eV}$, $\Pi_e'=\operatorname{diag}(1,0)$이다. $\mathbf c=U_v^\dagger\psi=(0.1+0.3i,\,0.9-0.3i)^{\mathsf T}$의 첫 성분을 읽으면 $P_e=0.10$이다.
3. **고정 순서 $(-z,+z)$.** $S=\begin{pmatrix}0&1\\1&0\end{pmatrix}$로 두 성분을 교환한다. 상태와 사영도 함께 변환한다.
$$
\psi'=S\psi,\qquad H_v'=SH_vS^\dagger,\qquad
\Pi_e'=S\Pi_eS^\dagger,\qquad
(\psi')^\dagger\Pi_e'\psi'=\psi^\dagger\Pi_e\psi=0.10 .
$$
   새 행렬의 윗줄 오른쪽은 $(3-4i)\,\mu\mathrm{eV}$이고 고유에너지는 여전히 $\pm5\,\mu\mathrm{eV}$다. 코드에서 $\psi$만 교환하고 이전 $\Pi_e$를 그대로 쓰면 $P_e=0.90$이 나온다. 두 값 모두 0과 1 사이이므로 확률의 범위만 검사해서는 이 오류를 찾을 수 없다.

\Needspace{48mm}

### 검산 2 · 4준위 기저 순서와 부분 추적 불변성

13장 예제 13.2의 4준위 상태($p_g=0.8, p_e=0.2, \theta_g=1.0, \theta_e=\theta_g+\pi/2$)를 다음 기저 순서에 맞춰 적는다. 바깥 인덱스는 스핀이다.

$$
\bigl(\lvert\uparrow,e\rangle,\ \lvert\uparrow,g\rangle,
\ \lvert\downarrow,e\rangle,\ \lvert\downarrow,g\rangle\bigr).
$$

성분을 $2\times 2$ 배열 $A$로 접으면 $\rho_s=A A^\dagger$다. 같은 상태를 인덱스 순열 $(0,2,1,3)$으로 밸리 바깥 순서에 놓거나(행=밸리, 열=스핀이므로 $\rho_s = A_{\mathrm{vo}}^\mathsf T A_{\mathrm{vo}}^*$), 고정 bare-valley 기저로 변환한 뒤($\Psi = (I_s\otimes U_v)\mathbf c$) 부분 추적을 수행해도 $\rho_s$와 $C_{xy}=\sqrt{0.68}\simeq 0.824621$은 정확히 불변이다.

\Needspace{125mm}

~~~python
import numpy as np

# 1. 2-level valley basis check (E_VS = 10 ueV, P_e = 0.10 in all three bases)
H = np.array([[0, 3+4j], [3-4j, 0]])
psi = np.array([1, 1j]) / np.sqrt(2)
energies, U = np.linalg.eigh(H)  # columns: g, e in ascending order
S = np.array([[0, 1], [1, 0]])
p = abs(np.vdot(U[:, -1], psi))**2
p_swapped = abs(np.vdot(S @ U[:, -1], S @ psi))**2
np.testing.assert_allclose([energies[1] - energies[0], p, p_swapped],
                           [10, 0.10, 0.10])

# 2. Four-level basis checks (Example 13.2, C_xy = sqrt(0.68))
th_g, th_e = 1.0, 1.0 + np.pi / 2
a_e, a_g = np.sqrt(0.2), np.sqrt(0.8)
c_so = np.array([a_e, a_g, a_e*np.exp(1j*th_e), a_g*np.exp(1j*th_g)])
c_so /= np.sqrt(2)
rho_so = c_so.reshape(2, 2) @ c_so.reshape(2, 2).conj().T
A_vo = c_so[[0, 2, 1, 3]].reshape(2, 2)
rho_vo = A_vo.T @ A_vo.conj()
psi_fix = np.kron(np.eye(2), U[:, [1, 0]]) @ c_so
rho_fix = psi_fix.reshape(2, 2) @ psi_fix.reshape(2, 2).conj().T
np.testing.assert_allclose(rho_so, rho_vo, atol=1e-14)
np.testing.assert_allclose(rho_so, rho_fix, atol=1e-14)
np.testing.assert_allclose(2 * abs(rho_so[1, 0]), np.sqrt(0.68), atol=1e-14)
~~~

NumPy의 `eigh`는 에너지 오름차순인 $(g,e)$로 열을 반환하므로, 교재의 $(e,g)$ 순서로 행렬을 구성할 때는 `U[:, [1, 0]]`처럼 고유벡터 열과 고유에너지 순서를 함께 바꾼다.


### 참고문헌

1. M. Künne et al., *Nature Communications* **15**, 4977 (2024). 식 (5). [DOI](https://doi.org/10.1038/s41467-024-49182-4)
2. M. Volmer et al., *Nature Communications* **17**, 5448 (2026). 식 (4). [DOI](https://doi.org/10.1038/s41467-026-74382-5)
3. NIST, *2022 CODATA Recommended Values of the Fundamental Physical Constants*. [NIST 자료](https://physics.nist.gov/cuu/pdf/all.pdf)
