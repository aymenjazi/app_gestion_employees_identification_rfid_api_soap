package org.sem31.projet_service_web_soap.Repositories;

import java.util.List;

import org.sem31.projet_service_web_soap.entities.tagRFID;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

@Repository
public interface tagRFIDRepository extends JpaRepository<tagRFID,Integer>{
	boolean existsByTag(String tag);
	List<tagRFID> findAllByEmpNull();
	tagRFID findByTag(String tag);

}