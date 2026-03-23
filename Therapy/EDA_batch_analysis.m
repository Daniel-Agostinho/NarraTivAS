function EDA_batch_analysis(Family, downsample_factor, path, EDA_folder, save_folder, generate_trigs, seg_size, processing_opts)
%% EDA data batch analysis
%
% Family = Structure with family data
% downsample_factor = factor by which EDA must be downsampled
% path = main path of experiment analysis
% EDA_folder = name of folder where to save organized EDA structure to
% input Ledalab
% save_folder = Name of folder where to save Ledalab results
% generate_trigs = true to generate evenly spaced triggers
% seg_size = segments' size to input gen_trigs (in seconds)
% processing_opts = input options matrix for Ledalab ([1 5 .01 1] - exports 
% the event-related data (for a response window of 1 to 5 sec after each 
% marker, with an SCR amplitude threshold of .01 muS) to .mat file 
% (the 1 at the end)
%
%%
family_ID = Family(1).ID(1:4);

if not(isfolder(fullfile(path, EDA_folder, family_ID)))
    mkdir(fullfile(path, EDA_folder, family_ID));
end

files = dir(fullfile(path, EDA_folder));

for i = 1:size(Family, 2) % Iterates over sessions
    for j = 1:size(Family(i).contents.Data, 2) % Iterates over family members
        existence = false;
        if any(strcmp(sprintf('%s_%s.mat', Family(i).ID, Family(i).contents.Data(j).ID), {files(:).name}), 'all')
            existence = true;
        end

        if ~existence
            if ~isempty(Family(i).contents.Data(j).session_EDA) && (~any(isnan(Family(i).contents.Data(j).session_EDA)))
                % data.conductance = double(Family(i).contents.Data(j).session_EDA'); 
                % data.time = double(Family(i).contents.Data(j).session_EDA_time);
                data.conductance = Family(i).contents.Data(j).session_EDA; 
                data.time = Family(i).contents.Data(j).session_EDA_time;
                data.timeoff = 0;

                if generate_trigs
                    [trig_times, trig, trig_id] = gen_trigs(Family(i).contents.fs_EDA, Family(i).contents.Data(j).session_EDA_time, seg_size, Family(i).contents.Data(j).session_EDA_corrupted_idx);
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

                save_path = fullfile(path, EDA_folder, family_ID, sprintf('%s_%s.mat', Family(i).ID, Family(i).contents.Data(j).ID));
                save(save_path, 'data', '-v7.3')
                clear data
            end
        end
    end
end

if not(isfolder(fullfile(path, 'EDA_Results', save_folder, family_ID)))
    mkdir(fullfile(path, 'EDA_Results', save_folder, family_ID));
end
cd(fullfile(path, 'EDA_Results', save_folder, family_ID))
Ledalab(fullfile(path, EDA_folder, family_ID), 'open', 'mat', 'downsample', downsample_factor, 'analyze', 'CDA', 'optimize', 6, 'export_era', processing_opts);

end