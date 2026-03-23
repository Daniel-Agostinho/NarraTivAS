function visualize_EDA_metrics(Family)

IDs = fieldnames(Family);

for i = 1:length(IDs)
    for j = 1:size(Family.(IDs{i}).Session, 2)
        flds = fieldnames(Family.(IDs{i}).Session);
        t = linspace(2.5, length(Family.(IDs{i}).Session(j).(flds{1}))*2.5, length(Family.(IDs{i}).Session(j).(flds{1})));
        for k = 1:length(flds)
            figure; sgtitle(sprintf('%s, Session %d, %s', IDs{i}, j, flds{k}));
            plot(t, Family.(IDs{i}).Session(j).(flds{k}), 'k'); axis tight; xlabel('time (s)'); ylabel('U.A');
            saveas(gcf, fullfile('Images', sprintf('%s_session%d_%s.png', IDs{i}, j, flds{k})))
        end
    end
end