function [trigs, trig_idx, trig_id] = gen_trigs(fs, t, seg_size)
%%
% fs = sampling frequency 
% t = time vector of the signal over which to generate triggers
% seg_size = segments' size (in seconds)
%%

trig_idx = [];
trigs = [];
trig_id = [];

trig_idx = 1:fs*seg_size:length(t);
trig_idx = trig_idx(1:end-1); % reject last segment, since duration is not equal to 1 min

trigs = t(trig_idx);
trig_id = 1:length(trigs);

end