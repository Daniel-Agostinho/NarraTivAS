function visualize_EDA(Family)
addpath 'E:\DecFire\Analysis\ledalab-master\main\util'

for i = 1:size(Family, 2)
    for j = 1:size(Family(i).Data, 2)
        if ~isempty(Family(i).Data(j).EDA)
            [t, filtEDA] = downsamp(Family(i).Data(j).t, Family(i).Data(j).EDA, 10, 'mean');
            figure; sgtitle(sprintf('%s, %s', Family(i).ID, Family(i).Data(j).ID));
            subplot(2,1,1); plot(Family(i).Data(j).t', Family(i).Data(j).EDA, 'k'); axis tight; xlabel('time (s)'); ylabel('microSiemens'); title('Raw')
            subplot(2,1,2); plot(t, filtEDA, 'k'); axis tight; xlabel('time (s)'); ylabel('microSiemens'); title('Clean')

            clear t filtEDA
        end
    
    end
end