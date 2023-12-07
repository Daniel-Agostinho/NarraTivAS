function dispData(Subject)

    for j = 1:size(Subject.Run, 2)
        
        if j == 1 
            run = 'RUN1';
        elseif j == 2
            run = 'RUN2';
        else
            run = 'RUN3';
        end
        
        if ~isempty(Subject.Run(j).Trig)

            labels = unique(Subject.Run(j).Trig);

        end

        labels_triggers = {'Autobiographic', 'Neutral'};

        color = {'c', 'm'};
        
        HR_mean(1:size(Subject.Run(j).trigLocs), 1) = mean(Subject.Run(j).HR);
        EDA_mean(1:size(Subject.Run(j).trigLocs), 1) = mean(Subject.Run(j).EDA);
        PPG_mean(1:size(Subject.Run(j).trigLocs), 1) = mean(Subject.Run(j).PPG);
        RESP_mean(1:size(Subject.Run(j).trigLocs), 1) = mean(Subject.Run(j).RESP);
        
        figure; sgtitle(sprintf('%s, %s', Subject.Run(j).ID, run));
        ax1 = subplot(221); hold on; plot(Subject.Run(j).tBIOPAC, Subject.Run(j).HR, 'k'); axis tight; title('Heart Rate'); xlabel('time (s)'); ylabel('Heart Rate (bpm)');
        
        if ~isempty(Subject.Run(j).EDA)

            ax2 = subplot(222); hold on; plot(Subject.Run(j).tBIOPAC, Subject.Run(j).EDA, 'k'); axis tight; title('EDA'); xlabel('time (s)'); ylabel('microSiemens');
        
        else

            ax2 = subplot(222);

        end

        ax3 = subplot(223); hold on; plot(Subject.Run(j).tSIEMENS, Subject.Run(j).PPG, 'k'); axis tight; title('PPG'); xlabel('time (s)'); ylabel('PPG (A.U.)');
        
        ax4 = subplot(224); hold on; plot(Subject.Run(j).tSIEMENS, Subject.Run(j).RESP, 'k'); axis tight; title('Respiration'); xlabel('time (s)'); ylabel('Respiration (A.U.)');
        
        for a = 1:size(labels,1)
            axes(ax1); plot(Subject.Run(j).trigLocs(Subject.Run(j).Trig == labels(a)), HR_mean(Subject.Run(j).Trig == labels(a)), '|', 'MarkerSize', 60, 'LineWidth', 2, 'MarkerEdgeColor', color{a});
            if ~isempty(Subject.Run(j).EDA)
            
                axes(ax2); plot(Subject.Run(j).trigLocs(Subject.Run(j).Trig == labels(a)), EDA_mean(Subject.Run(j).Trig == labels(a)), '|', 'MarkerSize', 60, 'LineWidth', 2, 'MarkerEdgeColor', color{a});
            
            end
            axes(ax3); plot(Subject.Run(j).trigLocs(Subject.Run(j).Trig == labels(a)), PPG_mean(Subject.Run(j).Trig == labels(a)), '|', 'MarkerSize', 60, 'LineWidth', 2, 'MarkerEdgeColor', color{a});
            axes(ax4); plot(Subject.Run(j).trigLocs(Subject.Run(j).Trig == labels(a)), RESP_mean(Subject.Run(j).Trig == labels(a)), '|', 'MarkerSize', 60, 'LineWidth', 2, 'MarkerEdgeColor', color{a});
        end
        %legend(['Signal', num2cell(string(labels'))]);

        legend(['Signal', labels_triggers]);
        linkaxes([ax1 ax2 ax3 ax4], 'x');
    
    end
     
end