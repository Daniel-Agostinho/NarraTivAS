function EDA_batch_analysis(Family, downsample_factor, path, generate_trigs, seg_size, processing_opts)
%% EDA data batch analysis
%
% Family = Structure with family data
% downsample_factor = factor by which EDA must be downsampled
% path = main path of experiment analysis
% generate_trigs = true to generate evenly spaced triggers
% type = type of events to generate
% seg_size = segments' size to input gen_trigs
% n_seg = number of segments to input gen_trigs
% processing_opts = input options matrix for Ledalab ([1 5 .01 1] - exports 
% the event-related data (for a response window of 1 to 5 sec after each 
% marker, with an SCR amplitude threshold of .01 muS) to .mat file 
% (the 1 at the end)
%
%%
family_ID = Family(1).ID(1:4);

folderName = 'EDA';
if not(isfolder(folderName))
    mkdir(fullfile(folderName, 'EDA_new'));
end

files = dir(folderName);
for i = 1:size(Family, 2) % Iterates over sessions
    for j = 1:size(Family(i).Data, 2) % Iterates over family members
        existence = false;
        if any(strcmp(sprintf('%s_%s.mat', Family(i).ID, Family(i).Data(j).ID), {files(:).name}), 'all')
            existence = true;
        end

        if ~existence
            if ~isempty(Family(i).Data(j).EDA) && (~any(isnan(Family(i).Data(j).EDA)))
                data.conductance = double(Family(i).Data(j).EDA'); 
                data.time = double(Family(i).Data(j).t);
                data.timeoff = 0;

                if generate_trigs
                    [trig_times, trig, trig_id] = gen_trigs(10, Family(i).Data(j).t, seg_size);
                else
                    % QUANDO TIVERMOS TRIGGERS
                    % if Subject(i).Run(j).Trig(end) == 2
                    %     trig_id = Subject(i).Run(j).Trig(1:end-1);
                    %     trig_times = Subject(i).Run(j).trigLocs(1:end-1);
                    % else
                    %     trig_id = Subject(i).Run(j).Trig;
                    %     trig_times = Subject(i).Run(j).trigLocs;
                    % end
                end

                for k = 1:length(trig)
                    [data.event(k).time] = trig_times(k);
                    [data.event(k).nid] = trig_id(k);
                    [data.event(k).name] = num2str(trig_id(k));
                    data.event(k).userdata = [];
                end

                save_path = fullfile(path, folderName, 'EDA_new', sprintf('%s_%s.mat', Family(i).ID, Family(i).Data(j).ID));
                save(save_path, 'data', '-v7.3')
                clear data
            end
        end
    end
end

if not(isfolder(fullfile('EDA_Results', family_ID)))
    mkdir(fullfile('EDA_Results', family_ID));
end
cd(fullfile('EDA_Results', family_ID))
Ledalab(fullfile(path, folderName, 'EDA_new'), 'open', 'mat', 'downsample', downsample_factor, 'analyze', 'CDA', 'optimize', 6, 'export_era', processing_opts);

end