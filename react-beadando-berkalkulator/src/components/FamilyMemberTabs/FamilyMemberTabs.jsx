import { useState, useEffect, useCallback } from "react";
import { Box, Tab, TabList, TabPanel, TabPanels, Tabs, IconButton } from "@chakra-ui/react";
import { AddIcon, DeleteIcon } from "@chakra-ui/icons";
import SalaryCalculator from "../SalaryCalculator/SalaryCalculator";
import PropTypes from 'prop-types';

const FamilyMemberTabs = ({ onTabsChange }) => {
  const [tabs, setTabs] = useState([{ id: 1, title: "Tag1", name: "", netto: 0 }]);
  
  const addTab = () => {
    const newTabId = tabs.length + 1;
    const newTab = { id: newTabId, title: `Tag${newTabId}`, name: "", netto : 0};
    setTabs([...tabs, newTab]);
  };
  
  const removeTab = (id) => {
    if (id !== 1) {
      setTabs(tabs.filter(tab => tab.id !== id));
    }
  };
  

  // Módosítások kezelése
  const handleSalaryChange = useCallback((id, netto) => {
    setTabs(tabs => tabs.map(tab => (tab.id === id ? { ...tab, netto } : tab)));
  }, []);

  const handleNameChange = useCallback((id, name) => {
    setTabs(tabs => tabs.map(tab => (tab.id === id ? { ...tab, name } : tab)));
  }, []);

  useEffect(() => {
    onTabsChange(tabs);
  }, [tabs, onTabsChange]);

  return (
    <Box mt={8} mb={8} mr={8} flexGrow={1}>
      <Box mt={4} mb={4}>
      </Box>
      <Tabs>
        <TabList>
          {tabs.map((tab) => (
            <Tab key={tab.id} bg={"rgb(227,227,230)"} mr={2} borderRadius={"15px"}>
              <Box display="flex" alignItems="center">
                {tab.name !== "" ? tab.name : tab.title}
              </Box>
            </Tab>
          ))}
          <IconButton
            icon={<AddIcon />}
            aria-label="Add Tab"
            onClick={addTab}
          />
        </TabList>
        <TabPanels mt={2}>
          {tabs.map((tab, index) => (
            <TabPanel key={tab.id} bg={"rgb(227,227,230)"} borderRadius={"15px"} height={"50rem"}>
               {index !== 0 && (
                  <IconButton
                    icon={<DeleteIcon />}
                    aria-label="Delete Tab"
                    size="xs"
                    onClick={() => removeTab(tab.id)}
                    ml={2}
                  />
                )}
              <SalaryCalculator name={tab.name} onNameChange={(name) => handleNameChange(tab.id, name)} onNetSalaryChange={(netto) => handleSalaryChange(tab.id, netto)}/>
            </TabPanel>
          ))}
        </TabPanels>
      </Tabs>
    </Box>
  );
};

FamilyMemberTabs.propTypes = {
  onTabsChange: PropTypes.func.isRequired,
};

export default FamilyMemberTabs;
