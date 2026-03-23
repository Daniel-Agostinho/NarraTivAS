function physiological_change(Family, ID_session_1, ID_session_2)
% Calculates the difference between EDA features from two sessions (session
% 2 - session 1)
%
% INPUTS:
%
% Family = Structure containing EDA Features from every session, for each family
% ID_session_1/ID_session_2 = IDs from the two sessions one wants to
% compare

family_members = fieldnames(Family);
family_ID_idx = strcmp(family_members, 'ID');
family_members = family_members(~family_ID_idx);

features = fieldnames(Family.(family_members{1}).Session);
ID_idx = strcmp(features, 'ID');
features = features(~ID_idx);

for i = 1:length(family_members)

    session_1_idx = strcmp([Family.(family_members{i}).Session(:).ID], ID_session_1);
    session_2_idx = strcmp([Family.(family_members{i}).Session(:).ID], ID_session_2);

    for j = 1:length(features)

        physio_change = NaN;
        mean_session_1 = NaN;
        std_session_1 = NaN;
        mean_session_2 = NaN;
        std_session_2 = NaN;


        data_session_1 = Family.(family_members{i}).Session(session_1_idx).(features{j});
        data_session_2 = Family.(family_members{i}).Session(session_2_idx).(features{j});

        if ~isempty(data_session_1) && ~isempty(data_session_2)
    
            mean_session_1 = mean(Family.(family_members{i}).Session(session_1_idx).(features{j}), "omitmissing");
            mean_session_2 = mean(Family.(family_members{i}).Session(session_2_idx).(features{j}), "omitmissing");

            std_session_1 = std(Family.(family_members{i}).Session(session_1_idx).(features{j}), "omitmissing");
            std_session_2 = std(Family.(family_members{i}).Session(session_2_idx).(features{j}), "omitmissing");
    
            physio_change = mean_session_2 - mean_session_1;

        end

        FamilyChange(i).(['mean_' features{j} '_' ID_session_1]) = mean_session_1;
        FamilyChange(i).(['std_' features{j} '_' ID_session_1]) = std_session_1;
        FamilyChange(i).(['mean_' features{j} '_' ID_session_2]) = mean_session_2;
        FamilyChange(i).(['std_' features{j} '_' ID_session_2]) = std_session_2;
        FamilyChange(i).([features{j} '_change']) = physio_change;

    end

    FamilyChange(i).ID = [Family.ID, '_', family_members{i}];
    
end

if not(isfolder('EDA_Change'))
    mkdir('EDA_Change');
end

save_path = fullfile('EDA_Change', Family.ID);
save(save_path, 'FamilyChange', '-v7.3')

end