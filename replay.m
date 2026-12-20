% Regenerate Table 4 of the Supporting Information of Asadi, Olson & Obradovic (2023),
% Network Neuroscience 7(1):22-47, in MATLAB or GNU Octave, and compare every cell.
% The stream is MATLAB's default (Mersenne Twister, seed 5489): rng('default') in MATLAB;
% Octave loads the same state from mt19937_seed5489_state.txt.

if exist('OCTAVE_VERSION', 'builtin')
  rand('state', load('mt19937_seed5489_state.txt'));
else
  rng('default');
end
u = rand(14012, 1);              % u(k+1) is draw position k (0-based)

% published table: aal_order, table_row, table_group, Region, AUC (ABIDE), AUC (HCP)
fid = fopen('table4_auc.csv');
fgetl(fid);
c = textscan(fid, '%f %f %f %[^,] %f %f', 'Delimiter', ',');
fclose(fid);
keep = ~isnan(c{1});                % drop the empty record after the last line
region = c{1}(keep);
pub = [c{5}(keep), c{6}(keep)];

% cells not claimed: region, column (1 = ABIDE, 2 = HCP), whole-number offset (NaN = no relation)
notClaimed = [
  2, 1, -10;
  3, 1, -10;
  4, 2, -10;
  5, 1, -10;
  6, 1, -10;
  8, 1, -10;
  9, 1, -11;
  10, 2, -10;
  15, 1, 3;
  15, 2, -1;
  16, 2, 2;
  21, 2, -10;
  24, 2, -8;
  25, 2, 7;
  26, 1, 20;
  31, 1, 11;
  31, 2, 2;
  32, 2, 13;
  33, 1, 7;
  35, 1, -10;
  35, 2, 20;
  36, 2, -8;
  39, 2, 10;
  40, 1, 17;
  40, 2, -15;
  45, 1, -10;
  45, 2, -10;
  63, 1, 10;
  63, 2, -18;
  66, 2, 4;
  80, 1, 8;
  80, 2, -7;
  81, 1, -6;
  86, 1, 20;
  89, 2, -10;
  91, 1, 20;
  92, 1, 10;
  93, 1, 4;
  94, 1, 25;
  96, 1, 10;
  109, 1, -10;
  32, 1, NaN;
  37, 1, NaN;
  37, 2, NaN;
  38, 1, NaN;
  38, 2, NaN;
  41, 1, NaN;
  41, 2, NaN;
  42, 1, NaN;
  42, 2, NaN;
  66, 1, NaN;
];

ok = 0; n = 0; nInt = 0; nIntOk = 0; nOther = 0;
for i = 1:numel(region)
  r = region(i);
  for col = 1:2
    if r <= 100
      if col == 1, p = 13687 + r; lo = 45; w = 30; else, p = 13887 + r; lo = 50; w = 25; end
    elseif r <= 109
      lo = 50; w = 25;
      if col == 1, p = 13988 + r - 101; else, p = 14000 + r - 101; end
    else
      lo = 50; w = 25;
      if col == 1, p = 14009 + r - 110; else, p = 13997 + r - 110; end
    end
    g = lo + w * u(p + 1);
    hit = find(notClaimed(:, 1) == r & notClaimed(:, 2) == col);
    if isempty(hit)
      n = n + 1;
      if abs(round(g * 1e4) / 1e4 - pub(i, col)) < 1e-9, ok = ok + 1; end
    elseif isnan(notClaimed(hit, 3))
      nOther = nOther + 1;
    else
      nInt = nInt + 1;
      if abs(round((g + notClaimed(hit, 3)) * 1e4) / 1e4 - pub(i, col)) < 1e-9, nIntOk = nIntOk + 1; end
    end
  end
end
fprintf('Cells equal to the draw plus a whole number (not counted): %d of %d\n', nIntOk, nInt);
fprintf('Cells with no relation to the draw at their position: %d\n', nOther);
fprintf('%d of %d claimed cells reproduced in MATLAB/Octave.\n', ok, n);
