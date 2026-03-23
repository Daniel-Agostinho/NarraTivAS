function eda_preprocessing(F)

for i = 1:size(F, 2)
    for j = 1:size(F(i).Data, 2)
        % Moving Average filtering for EDA before downsampling with Ledalab
        win_length = round(0.4*F(i).Data(j).f);
        window = ones(1, win_length + 1);
        window = window/sum(window);
        EDA = [ones(1, win_length/2)*F(i).Data(j).EDA(1), F(i).Data(j).EDA', ones(1, win_length/2)*F(i).Data(j).EDA(end)];
        filtEDA = conv(EDA, window);
        filtEDA = filtEDA(1+win_length:end-win_length);

        % Plot signals to assess preprocessing quality
        figure; sgtitle(sprintf('%s, %s', F(i).ID, F(i).Data(j).ID));
        ax1 = subplot(2,1,1); plot(F(i).Data(j).t', F(i).Data(j).EDA, 'k'); axis tight; xlabel('time (s)'); ylabel('microSiemens'); title('Raw')
        ax2 = subplot(2,1,2); plot(F(i).Data(j).t, filtEDA, 'k'); axis tight; xlabel('time (s)'); ylabel('microSiemens'); title('Clean')
        linkaxes([ax1 ax2], 'xy')
        
    end
end


end