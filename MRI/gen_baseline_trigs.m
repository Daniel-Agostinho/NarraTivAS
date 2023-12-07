function [trig_ids, trig_locs, trig_samples] = gen_baseline_trigs(original_trig_ids, original_trig_locs, original_trig_samples, fs)

n = 1;

for i = 1:length(original_trig_ids)

    trig_ids(n) = 0;
    trig_ids(n+1) = original_trig_ids(i);

    trig_locs(n) = original_trig_locs(i) - 20;
    trig_locs(n+1) = original_trig_locs(i);

    trig_samples(n) = original_trig_samples(i) - 20*fs;
    trig_samples(n+1) = original_trig_samples(i);

    n = n + 2;

end

end