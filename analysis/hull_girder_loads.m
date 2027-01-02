% Wave-induced hull girder bending moments, Leander Class / HMS Monarch
% Reconstruction of Report Figure 13 using IACS UR S11:
%   Hog: Mw(+) = +190*M*C*L^2*B*Cb*1e-3          [kNm]
%   Sag: Mw(-) = -110*M*C*L^2*B*(Cb+0.7)*1e-3    [kNm]
%   C  = 10.75 - ((300-L)/100)^1.5   (90 <= L <= 300 m)
%   Cb not less than 0.6; M = 0 -> 1 at 0.4L, 1 to 0.65L, -> 0 at FP

L = 113.4;  B = 13.1;  T = 5.8;  disp_t = 2930;  rho = 1.025;

Cb_actual = (disp_t/rho) / (L*B*T);
Cb = max(Cb_actual, 0.6);
C  = 10.75 - ((300 - L)/100)^1.5;

x = linspace(0, L, 1001);
M = interp1([0 0.40 0.65 1.0]*L, [0 1 1 0], x);

hog =  190 .* M .* C .* L^2 .* B .* Cb        .* 1e-3;
sag = -110 .* M .* C .* L^2 .* B .* (Cb + 0.7) .* 1e-3;

P_hog = 4*max(hog)/L;      % equivalent midship point load, kN
P_sag = 4*abs(min(sag))/L;

fprintf('Cb actual %.3f, used %.3f, C = %.3f\n', Cb_actual, Cb, C);
fprintf('Peak hog %.0f kNm, peak sag %.0f kNm\n', max(hog), min(sag));
fprintf('Equivalent point load: hog %.0f kN, sag %.0f kN\n', P_hog, P_sag);

subplot(2,1,1); plot(x, hog, 'b', 'LineWidth', 2); grid on
title('Hogging Moment along the Length'); ylabel('Hogging Moment (kNm)');
subplot(2,1,2); plot(x, sag, 'r', 'LineWidth', 2); grid on
title('Sagging Moment along the Length'); ylabel('Sagging Moment (kNm)');
xlabel('Length (m)');
