function save_EDA_phasic_tonic(path, family, Family)
%% Save phasic and tonic data from Ledalab analysis (session data but not baseline data)
%
% INPUTS:
%
% path = path of Ledalab EDA input structures
% family = family's ID
% Family = Structure with the family's data

EDA_files = dir(fullfile(path, family));
EDA_files([EDA_files.isdir]) = [];

session_pat = 'N' + digitsPattern(3) + '_' + 'S' + digitsPattern(1);
session_ID = extract({EDA_files(:).name}, session_pat);
session_ID = unique(session_ID);

ID_pat = '_' + (lettersPattern(1) | alphanumericsPattern(2) | alphanumericsPattern(3)) + '.mat';
IDs = extract({EDA_files(:).name}, ID_pat);
IDs = unique(IDs); IDs = erase(IDs, '_'); IDs = erase(IDs, '.mat');

for i = 1:length(session_ID)

    session_idx = strcmp({Family(:).ID}, session_ID(i));

    for j = 1:length(IDs)

        pat = strcat(session_ID(i), '_', IDs(j));
        file_idx = contains({EDA_files(:).name}, pat);

        ID_idx = strcmp({Family(session_idx).contents.Data(:).ID}, IDs(j));
        
        if sum(file_idx ~= 0) && sum(ID_idx ~= 0)

            EDA = load(fullfile(path, family, EDA_files(file_idx).name));

            if isfield(EDA, 'analysis')

                Family(session_idx).contents.Data(ID_idx).session_phasic = EDA.analysis.phasicData;
                Family(session_idx).contents.Data(ID_idx).session_tonic = EDA.analysis.tonicData;
    
                figure;
                subplot(311); plot(Family(session_idx).contents.Data(ID_idx).session_EDA_time, Family(session_idx).contents.Data(ID_idx).session_EDA);
                title('EDA'); xlabel('Time (s)'); ylabel("EDA (uS)");
                subplot(312); plot(Family(session_idx).contents.Data(ID_idx).session_EDA_time, Family(session_idx).contents.Data(ID_idx).session_phasic);
                title('Phasic Data'); xlabel('Time (s)'); ylabel("EDA's phasic response (uS)");
                subplot(313); plot(Family(session_idx).contents.Data(ID_idx).session_EDA_time, Family(session_idx).contents.Data(ID_idx).session_tonic);
                title('Tonic Data'); xlabel('Time (s)'); ylabel("EDA's tonic response (uS)");
                sgtitle(sprintf('%s, %s', session_ID{i}, IDs{j}))

            end

        end
        
    end
end

save_path = fullfile('Clean', family);
save(save_path, 'Family', '-v7.3')

end