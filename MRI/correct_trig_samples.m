function trig_samples = correct_trig_samples(original_trig_samples, fs)

n = 1;

for i = 1:length(original_trig_samples)

    trig_samples(n) = original_trig_samples(i) - 20*fs;
    trig_samples(n+1) = original_trig_samples(i);

    n = n+2;

end

end